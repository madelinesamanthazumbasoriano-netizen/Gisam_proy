"""Índice ML para organizar conocimiento psicológico educativo."""
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
import sqlite3
from typing import TypedDict, cast

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

import config

MODELO_PATH: Path = config.MODELS_DIR / "indice_conocimiento.joblib"


class PaqueteModelo(TypedDict):
    vectorizador: TfidfVectorizer
    clasificador: LogisticRegression
    entrenado_en: str
    fragmentos: int
    categorias: list[str]


class ResultadoClasificacion(TypedDict):
    tema: str
    confianza: float
    fragmentos_entrenamiento: int


def _categoria(fuente: str) -> str:
    nombre = fuente.casefold()
    if "expresión" in nombre or "expresion" in nombre or "apa" in nombre:
        return "expresion_emocional"
    if "cuidado" in nombre or "nimh" in nombre:
        return "autocuidado"
    return "salud_mental_general"


def _fragmentos(contenido: str) -> list[str]:
    partes = [" ".join(parte.split()) for parte in contenido.split("\n")]
    return [parte[:800] for parte in partes if 80 <= len(parte) <= 2_000]


def entrenar_indice_desde_fuentes() -> dict[str, object]:
    """Entrena únicamente con documentos aprobados de fuentes permitidas."""
    with sqlite3.connect(config.DB_PATH) as db:
        filas = db.execute(
            "SELECT fuente, contenido FROM conocimiento_web WHERE estado='aprobado'"
        ).fetchall()

    textos: list[str] = []
    etiquetas: list[str] = []
    for fuente_raw, contenido_raw in filas:
        if not isinstance(fuente_raw, str) or not isinstance(contenido_raw, str):
            continue
        categoria = _categoria(fuente_raw)
        for fragmento in _fragmentos(contenido_raw):
            textos.append(fragmento)
            etiquetas.append(categoria)

    if len(textos) < config.WEB_MIN_INDEX_FRAGMENTS or len(set(etiquetas)) < 2:
        return {"entrenado": False, "motivo": "fuentes o fragmentos insuficientes"}

    vectorizador = TfidfVectorizer(
        lowercase=True,
        strip_accents="unicode",
        ngram_range=(1, 2),
        max_features=4_000,
    )
    matriz = vectorizador.fit_transform(textos)
    clasificador = LogisticRegression(max_iter=500, class_weight="balanced")
    clasificador.fit(matriz, etiquetas)

    config.MODELS_DIR.mkdir(parents=True, exist_ok=True)
    paquete: PaqueteModelo = {
        "vectorizador": vectorizador,
        "clasificador": clasificador,
        "entrenado_en": datetime.now(timezone.utc).isoformat(),
        "fragmentos": len(textos),
        "categorias": sorted(set(etiquetas)),
    }
    joblib.dump(paquete, MODELO_PATH)
    return {
        "entrenado": True,
        "fragmentos": len(textos),
        "categorias": paquete["categorias"],
    }


def _cargar_paquete() -> PaqueteModelo | None:
    if not MODELO_PATH.is_file():
        return None
    try:
        objeto: object = joblib.load(MODELO_PATH)
    except (OSError, ValueError, EOFError, AttributeError):
        return None
    if not isinstance(objeto, dict):
        return None

    paquete = cast(dict[str, object], objeto)
    vectorizador = paquete.get("vectorizador")
    clasificador = paquete.get("clasificador")
    entrenado_en = paquete.get("entrenado_en")
    fragmentos = paquete.get("fragmentos")
    categorias = paquete.get("categorias")

    if not isinstance(vectorizador, TfidfVectorizer):
        return None
    if not isinstance(clasificador, LogisticRegression):
        return None
    if not isinstance(entrenado_en, str) or not isinstance(fragmentos, int):
        return None
    if not isinstance(categorias, list) or not all(isinstance(c, str) for c in categorias):
        return None

    return {
        "vectorizador": vectorizador,
        "clasificador": clasificador,
        "entrenado_en": entrenado_en,
        "fragmentos": fragmentos,
        "categorias": cast(list[str], categorias),
    }


def clasificar_consulta(texto: str) -> ResultadoClasificacion | None:
    """Clasifica el tema documental; no diagnostica ni determina estados clínicos."""
    texto_limpio = texto.strip()
    if not texto_limpio:
        return None

    paquete = _cargar_paquete()
    if paquete is None:
        return None

    matriz = paquete["vectorizador"].transform([texto_limpio])
    probabilidades = paquete["clasificador"].predict_proba(matriz)[0]
    indice = int(probabilidades.argmax())
    confianza = float(probabilidades[indice])
    clases = paquete["clasificador"].classes_
    if indice >= len(clases):
        return None

    return {
        "tema": str(clases[indice]) if confianza >= 0.65 else "sin_clasificar",
        "confianza": round(confianza, 3),
        "fragmentos_entrenamiento": paquete["fragmentos"],
    }
