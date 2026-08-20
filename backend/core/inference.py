"""Adaptadores de inferencia ML y DL sin lógica conversacional."""
from __future__ import annotations

from collections.abc import Sequence

import numpy as np
from numpy.typing import ArrayLike, NDArray
import torch

from core.preprocessing import preparar_input_dl, preparar_input_ml
from models.dl_model import DEVICE, INPUT_SIZE, ModeloDL, vectorizar_texto
from models.ml_model import ModeloML, predecir_ml


def inferir_ml(
    features: Sequence[float] | ArrayLike,
    modelo: ModeloML | None,
) -> NDArray[np.float64]:
    entrada = preparar_input_ml(features)
    return predecir_ml(entrada, modelo)


def inferir_dl(
    modelo: ModeloDL,
    texto: str,
    emocion: str,
) -> NDArray[np.float64]:
    embedding = vectorizar_texto(texto, emocion)

    entrada = preparar_input_dl(
        embedding,
        expected_features=INPUT_SIZE,
        device=DEVICE,
    )

    with torch.inference_mode():
        salida = modelo(entrada)
        probabilidades = torch.softmax(salida, dim=1)

    probabilidades_tensor = (
        probabilidades
        .squeeze(0)
        .detach()
        .cpu()
    )

    convertir_numpy = getattr(probabilidades_tensor, "numpy")

    probabilidades_numpy = np.asarray(
        convertir_numpy(force=True),
        dtype=np.float64,
    )

    return probabilidades_numpy
