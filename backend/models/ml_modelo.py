"""Modelo ML de GISAM para clasificación de tipo de respuesta."""
from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any

import joblib
import numpy as np
from numpy.typing import ArrayLike, NDArray
from sklearn.linear_model import LogisticRegression

NUM_CLASES = 4
MODEL_PATH = Path(__file__).resolve().parent / "modelo_ml.joblib"


class ModeloML:
    """Clasificador ML persistente con estado explícito de entrenamiento."""

    def __init__(self) -> None:
        self.clasificador = LogisticRegression(
            max_iter=500,
            class_weight="balanced",
        )
        self.entrenado: bool = False


def cargar_modelo_ml() -> ModeloML:
    """Carga el modelo persistido si existe; de lo contrario crea uno vacío."""
    modelo = ModeloML()
    if not MODEL_PATH.is_file():
        return modelo

    try:
        paquete: object = joblib.load(MODEL_PATH)
        if not isinstance(paquete, dict):
            return modelo

        clasificador = paquete.get("clasificador")
        if not isinstance(clasificador, LogisticRegression):
            return modelo

        modelo.clasificador = clasificador
        modelo.entrenado = bool(paquete.get("entrenado", False))
    except (OSError, ValueError, EOFError, AttributeError):
        modelo.entrenado = False

    return modelo


def guardar_modelo_ml(
    modelo: ModeloML,
    *,
    ejemplos: int = 0,
) -> None:
    """Guarda el clasificador ML de forma atómica."""
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    temporal = MODEL_PATH.with_suffix(".tmp")
    paquete = {
        "clasificador": modelo.clasificador,
        "entrenado": modelo.entrenado,
        "ejemplos": ejemplos,
    }
    joblib.dump(paquete, temporal)
    temporal.replace(MODEL_PATH)


def entrenar_ml(
    X: ArrayLike,
    y: ArrayLike,
    modelo: ModeloML | None = None,
) -> ModeloML:
    """Entrena ML con datos previamente validados."""
    modelo = modelo or ModeloML()

    x_array: NDArray[np.float64] = np.asarray(X, dtype=np.float64)
    y_array: NDArray[np.int64] = np.asarray(y, dtype=np.int64)

    if x_array.ndim != 2 or x_array.shape[0] == 0:
        raise ValueError("X debe ser una matriz no vacía")
    if y_array.ndim != 1 or y_array.shape[0] != x_array.shape[0]:
        raise ValueError("X e y deben tener el mismo número de ejemplos")
    if len(np.unique(y_array)) < 2:
        raise ValueError("Se requieren al menos dos clases para entrenar ML")

    modelo.clasificador.fit(x_array, y_array)
    modelo.entrenado = True
    return modelo


def predecir_ml(
    x: ArrayLike,
    modelo: ModeloML | None = None,
) -> NDArray[np.float64]:
    """Devuelve una distribución de probabilidad de tamaño NUM_CLASES."""
    modelo = modelo or ModeloML()
    entrada = np.asarray(x, dtype=np.float64)

    if entrada.ndim == 1:
        entrada = entrada.reshape(1, -1)
    elif entrada.ndim != 2 or entrada.shape[0] != 1:
        raise ValueError("x debe tener forma (n_features,) o (1, n_features)")

    if entrada.shape[1] == 0 or not np.isfinite(entrada).all():
        raise ValueError("x debe contener características numéricas finitas")

    if not modelo.entrenado:
        return np.array([0.10, 0.55, 0.20, 0.15], dtype=np.float64)

    clases = np.asarray(modelo.clasificador.classes_, dtype=np.int64)
    probabilidades = np.asarray(
        modelo.clasificador.predict_proba(entrada),
        dtype=np.float64,
    )

    probs = np.zeros(NUM_CLASES, dtype=np.float64)
    for indice, clase in enumerate(clases):
        if 0 <= int(clase) < NUM_CLASES:
            probs[int(clase)] = probabilidades[0, indice]

    total = float(probs.sum())
    if total <= 0.0:
        return np.full(NUM_CLASES, 1.0 / NUM_CLASES, dtype=np.float64)
    return probs / total


def extraer_features(texto: str, emocion: str) -> list[float]:
    """Extrae características numéricas simples y reproducibles."""
    emocion_valor = (
        int(hashlib.sha256(emocion.encode("utf-8")).hexdigest()[:8], 16) % 10
    ) / 10.0

    texto_normalizado = texto.casefold()
    return [
        float(len(texto)) / 100.0,
        float(texto_normalizado.count("no")),
        float(texto_normalizado.count("si")),
        float(emocion_valor),
    ]
