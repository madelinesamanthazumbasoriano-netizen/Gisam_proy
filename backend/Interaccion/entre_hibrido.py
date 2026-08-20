"""Preparación de datos para el entrenamiento híbrido ML + DL."""

from __future__ import annotations

from typing import Any

import numpy as np
from numpy.typing import NDArray

from models.dl_modelo import vector_dl
from models.ml_modelo import extraer_features


TipoDato = tuple[str, str, str, int]

VectorML = NDArray[np.float32]
VectorDL = NDArray[np.float32]


def preparar_datos(
    datos: list[TipoDato],
) -> tuple[
    list[Any],
    list[VectorDL],
    list[int],
]:
    """Prepara los datos para los modelos ML y DL.

    Cada registro debe contener:

    texto_usuario, emocion, cognicion, tipo_respuesta

    La cognición se conserva en el dataset, pero actualmente
    no se utiliza para generar los vectores de entrada.
    """

    x_ml: list[Any] = []
    x_dl: list[VectorDL] = []
    y: list[int] = []

    for texto, emocion, _cognicion, tipo in datos:
        caracteristicas_ml = extraer_features(
            texto,
            emocion,
        )

        vector = vector_dl(
            texto,
            emocion,
        )

        x_ml.append(caracteristicas_ml)
        x_dl.append(vector)
        y.append(tipo)

    return x_ml, x_dl, y