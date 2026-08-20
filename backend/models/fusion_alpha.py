import numpy as np
from numpy.typing import ArrayLike, NDArray
def fusionar(
    pred_ml: ArrayLike,
    pred_dl: ArrayLike,
    alpha: float = 0.5,
) -> NDArray[np.float64]:

    """Fusiona distribuciones y devuelve probabilidades normalizadas."""
    if not 0 <= alpha <= 1:
        raise ValueError("alpha debe estar entre 0 y 1")
    ml, dl = np.asarray(pred_ml, dtype=float), np.asarray(pred_dl, dtype=float)
    if ml.shape != dl.shape:
        raise ValueError("Las predicciones ML y DL deben tener la misma dimensión")
    resultado = alpha * ml + (1 - alpha) * dl
    total = resultado.sum()
    return resultado / total if total > 0 else np.ones_like(resultado) / len(resultado)
