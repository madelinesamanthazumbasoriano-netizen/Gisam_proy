"""Entrenamiento local, explícito y validado para el clasificador DL."""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path
import tempfile
from typing import TypedDict
from typing import cast
import numpy as np
import torch
import torch.nn as nn

from models.dl_model import (
    DEVICE,
    MODEL_PATH,
    ModeloDL,
    vectorizar_texto,
)

class DatosJSON(TypedDict):
    """Estructura intermedia para datos JSON."""
    texto: object
    emocion: object
    tipo: object

RUTA_DATOS = Path(__file__).resolve().parent / "datos_entrenamiento.json"

EMOCIONES_VALIDAS = {
    "neutral",
    "ansiedad",
    "tristeza",
    "enojo",
    "felicidad",
}

TIPOS_VALIDOS = {0, 1, 2, 3}

MIN_EJEMPLOS = 12


class EjemploEntrenamiento(TypedDict):
    """Estructura validada de un ejemplo de entrenamiento."""

    texto: str
    emocion: str
    tipo: int


class MetadatosEntrenamiento(TypedDict):
    """Información generada después del entrenamiento."""

    ejemplos: int
    clases: dict[int, int]
    precision_entrenamiento: float


def cargar_ejemplos() -> list[EjemploEntrenamiento]:
    """Carga y valida los ejemplos almacenados localmente."""
    ejemplos: list[EjemploEntrenamiento] = []

    if not RUTA_DATOS.is_file():
        return ejemplos

    with RUTA_DATOS.open(
        "r",
        encoding="utf-8",
    ) as archivo:
        datos: object = json.load(archivo)

    if not isinstance(datos, list):
        raise ValueError(
            "El archivo de entrenamiento debe contener una lista"
        )

    elementos = cast(list[object], datos)

    for elemento in elementos:
        if not isinstance(elemento, dict):
            raise ValueError(
                "Cada ejemplo de entrenamiento debe ser un objeto"
            )

        elemento = cast(dict[str, object], elemento)

        texto = elemento.get("texto")
        emocion = elemento.get("emocion")
        tipo = elemento.get("tipo")

        if not isinstance(texto, str):
            raise ValueError(
                "El campo 'texto' debe ser una cadena"
            )

        if not isinstance(emocion, str):
            raise ValueError(
                "El campo 'emocion' debe ser una cadena"
            )

        if not isinstance(tipo, int):
            raise ValueError(
                "El campo 'tipo' debe ser un entero"
            )

        ejemplo: EjemploEntrenamiento = {
            "texto": texto,
            "emocion": emocion,
            "tipo": tipo,
        }

        _validar(ejemplo)
        ejemplos.append(ejemplo)

    return ejemplos
def _validar(
    ejemplo: EjemploEntrenamiento,
) -> None:
    """Valida un ejemplo individual de entrenamiento."""
    texto = ejemplo["texto"]
    emocion = ejemplo["emocion"]
    tipo = ejemplo["tipo"]

    if len(texto.strip()) < 3:
        raise ValueError(
            "El texto debe tener al menos tres caracteres"
        )

    if emocion not in EMOCIONES_VALIDAS:
        raise ValueError(
            f"Emoción no reconocida: {emocion}"
        )

    if tipo not in TIPOS_VALIDOS:
        raise ValueError(
            "Tipo de respuesta debe estar entre 0 y 3"
        )


def agregar_ejemplo(
    texto: str,
    emocion: str,
    tipo: int,
) -> int:
    """Agrega un ejemplo validado y lo guarda de forma atómica."""
    ejemplo: EjemploEntrenamiento = {
        "texto": texto.strip(),
        "emocion": emocion,
        "tipo": tipo,
    }

    _validar(ejemplo)

    datos = cargar_ejemplos()
    datos.append(ejemplo)

    # Escritura atómica: una interrupción no corrompe los ejemplos.
    with tempfile.NamedTemporaryFile(
        "w",
        encoding="utf-8",
        delete=False,
        dir=RUTA_DATOS.parent,
        suffix=".tmp",
    ) as temporal:
        json.dump(
            datos,
            temporal,
            ensure_ascii=False,
            indent=2,
        )
        ruta_temporal = Path(temporal.name)

    ruta_temporal.replace(RUTA_DATOS)

    return len(datos)


def entrenar_modelo(
    epochs: int = 80,
) -> tuple[ModeloDL, MetadatosEntrenamiento]:
    """Entrena el modelo DL utilizando los ejemplos locales validados."""
    if epochs <= 0:
        raise ValueError(
            "epochs debe ser mayor que cero"
        )

    datos = cargar_ejemplos()

    if len(datos) < MIN_EJEMPLOS:
        raise ValueError(
            f"Se requieren al menos {MIN_EJEMPLOS} ejemplos; "
            f"hay {len(datos)}"
        )

    clases: Counter[int] = Counter(
        ejemplo["tipo"]
        for ejemplo in datos
    )

    if len(clases) < 2:
        raise ValueError(
            "Se requieren al menos dos tipos de respuesta"
        )

    if any(
        cantidad < 2
        for cantidad in clases.values()
    ):
        raise ValueError(
            "Se requieren al menos dos ejemplos por tipo"
        )

    # Crear matriz de características.
    caracteristicas = [
        vectorizar_texto(
            ejemplo["texto"],
            ejemplo["emocion"],
        )
        for ejemplo in datos
    ]

    x_numpy = np.asarray(
        caracteristicas,
        dtype=np.float32,
    )

    x = torch.as_tensor(
        x_numpy,
        dtype=torch.float32,
        device=DEVICE,
    )

    y_numpy = np.asarray(
        [
            ejemplo["tipo"]
            for ejemplo in datos
        ],
        dtype=np.int64,
    )

    y = torch.as_tensor(
        y_numpy,
        dtype=torch.long,
        device=DEVICE,
    )

    modelo = ModeloDL().to(DEVICE)

    criterio = nn.CrossEntropyLoss()

    modelo.train()
    optimizador: torch.optim.AdamW = torch.optim.AdamW(
        modelo.parameters(),
        lr=0.001,
        weight_decay=0.01,
    )

    criterio = nn.CrossEntropyLoss()

    modelo.train()

    for _ in range(epochs):
        optimizador.zero_grad()

        salida = modelo(x)

        perdida = criterio(
            salida,
            y,
        )

        perdida.backward()
        optimizador.step()
    # Evaluación del entrenamiento.
    modelo.eval()

    with torch.inference_mode():
        predicciones = modelo(x).argmax(
            dim=1
        )

        precision_tensor = (
            predicciones == y
        ).float().mean()

        precision = float(
            precision_tensor.item()
        )

    metadatos: MetadatosEntrenamiento = {
        "ejemplos": len(datos),
        "clases": dict(clases),
        "precision_entrenamiento": round(
            precision,
            3,
        ),
    }

    # Guardado atómico del modelo.
    with tempfile.NamedTemporaryFile(
        delete=False,
        dir=MODEL_PATH.parent,
        suffix=".pth",
    ) as temporal:
        ruta_temporal = Path(
            temporal.name
        )

    torch.save(
        {
            "state_dict": modelo.state_dict(),
            "metadata": metadatos,
        },
        ruta_temporal,
    )

    ruta_temporal.replace(
        MODEL_PATH
    )

    modelo.entrenado = True

    return modelo, metadatos