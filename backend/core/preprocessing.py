"""Preparación pura y validada de entradas para ML y DL."""
from __future__ import annotations

from collections.abc import Sequence
from typing import TypeAlias

import numpy as np
from numpy.typing import ArrayLike, NDArray
import torch

Float32Vector: TypeAlias = NDArray[np.float32]


def _como_vector_float32(valores: Sequence[float] | ArrayLike, esperado: int | None = None) -> Float32Vector:
    vector = np.asarray(valores, dtype=np.float32)
    if vector.ndim == 2 and vector.shape[0] == 1:
        vector = vector[0]
    if vector.ndim != 1 or vector.size == 0:
        raise ValueError("La entrada debe ser un vector no vacío de una dimensión")
    if esperado is not None and vector.size != esperado:
        raise ValueError(f"Se esperaban {esperado} características y se recibieron {vector.size}")
    if not np.isfinite(vector).all():
        raise ValueError("Las características deben ser valores numéricos finitos")
    return np.ascontiguousarray(vector, dtype=np.float32)


def preparar_input_ml(
    features: Sequence[float] | ArrayLike,
    expected_features: int | None = None,
) -> NDArray[np.float32]:
    """Normaliza características ML a ``float32`` y forma ``(1, n_features)``."""
    return _como_vector_float32(features, expected_features).reshape(1, -1)


def preparar_input_dl(
    embedding: Sequence[float] | ArrayLike,
    *,
    expected_features: int | None = None,
    device: torch.device | str | None = None,
) -> torch.Tensor:
    """Convierte un embedding a tensor ``float32`` con batch de tamaño uno.

    ``torch.as_tensor`` evita copias innecesarias cuando el array ya es contiguo,
    ``float32`` y está en CPU.
    """
    vector = _como_vector_float32(embedding, expected_features)
    return torch.as_tensor(vector, dtype=torch.float32, device=device).unsqueeze(0)
