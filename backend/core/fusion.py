"""Fusión validada de probabilidades de modelos."""
from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike, NDArray

from models.fusion_alpha import fusionar


def fusionar_predicciones(
    prediccion_ml: ArrayLike,
    prediccion_dl: ArrayLike,
    *,
    alpha: float = 0.5,
) -> NDArray[np.float64]:
    return np.asarray(fusionar(prediccion_ml, prediccion_dl, alpha=alpha), dtype=np.float64)
