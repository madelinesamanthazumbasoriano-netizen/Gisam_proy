"""Modelo de Deep Learning para clasificación de texto y emoción."""

from __future__ import annotations

import hashlib

from pathlib import Path
from typing import cast
import numpy as np
import torch
import torch.nn as nn
from numpy.typing import NDArray


# ======================
# CONFIG
# ======================

INPUT_SIZE = 128
HIDDEN_SIZE = 64
OUTPUT_SIZE = 4

MODEL_PATH = Path(__file__).resolve().parent / "modelo_dl.pth"

DEVICE = torch.device(
    "cuda"
    if torch.cuda.is_available()
    else "cpu"
)


# ======================
# MODELO
# ======================

class ModeloDL(nn.Module):
    """Modelo neuronal para clasificación."""

    entrenado: bool

    def __init__(self) -> None:
        super().__init__()

        self.entrenado = False

        self.net = nn.Sequential(
            nn.Linear(
                INPUT_SIZE,
                HIDDEN_SIZE,
            ),
            nn.ReLU(),
            nn.Dropout(0.3),
            nn.Linear(
                HIDDEN_SIZE,
                HIDDEN_SIZE,
            ),
            nn.ReLU(),
            nn.Linear(
                HIDDEN_SIZE,
                OUTPUT_SIZE,
            ),
        )

    def forward(
        self,
        x: torch.Tensor,
    ) -> torch.Tensor:
        return self.net(x)


# ======================
# CARGA DEL MODELO
# ======================

def cargar_modelo_dl() -> ModeloDL:
    """Carga el modelo DL entrenado si existe."""

    modelo = ModeloDL().to(DEVICE)
    modelo.entrenado = False

    if not MODEL_PATH.is_file():
        print(
            "Modelo DL pendiente de entrenamiento. "
            "Di 'modo entrenamiento' para crear ejemplos por voz."
        )
        modelo.eval()
        return modelo

    try:
        try:
            paquete = torch.load(
                MODEL_PATH,
                map_location=DEVICE,
                weights_only=True,
            )
        except TypeError:
            paquete = torch.load(
                MODEL_PATH,
                map_location=DEVICE,
            )

        if isinstance(paquete, dict):
            paquete_typed = cast(
                dict[str, object],
                paquete,
            )

            pesos = paquete_typed.get(
                "state_dict",
                paquete_typed,
            )
        else:
            pesos = paquete

        if not isinstance(pesos, dict):
            raise TypeError(
                "El archivo del modelo no contiene "
                "un state_dict válido"
            )

        pesos_typed = cast(
            dict[str, torch.Tensor],
            pesos,
        )

        modelo.load_state_dict(
            pesos_typed,
        )

        modelo.entrenado = True

        print(
            "Modelo DL entrenado cargado correctamente"
        )

    except (
        OSError,
        RuntimeError,
        KeyError,
        TypeError,
    ) as error:
        print(
            f"Modelo DL no utilizable "
            f"({type(error).__name__}); "
            "se usará el modo base."
        )

    modelo.eval()
    return modelo


# ======================
# PREPROCESAMIENTO
# ======================

def vectorizar_texto(
    texto: str,
    emocion: str = "neutral",
) -> NDArray[np.float32]:
    """
    Convierte texto y emoción en un vector numérico.

    Implementación simple basada en hashing de palabras.
    """

    vector: NDArray[np.float32] = np.zeros(
        INPUT_SIZE,
        dtype=np.float32,
    )

    texto = texto.lower()

    for palabra in texto.split():
        idx = (
            int(
                hashlib.sha256(
                    palabra.encode("utf-8")
                ).hexdigest(),
                16,
            )
            % INPUT_SIZE
        )

        vector[idx] += 1.0

    emocion_map: dict[str, float] = {
        "tristeza": 0.5,
        "ansiedad": 0.7,
        "enojo": 1.0,
        "felicidad": -0.5,
        "neutral": 0.0,
    }

    vector[0] += emocion_map.get(
        emocion,
        0.0,
    )

    return vector


# ======================
# INFERENCIA
# ======================

def predecir_dl(
    modelo: ModeloDL,
    texto: str,
    emocion: str = "neutral",
) -> NDArray[np.float32]:
    """Devuelve probabilidades de las clases."""

    vector = vectorizar_texto(
        texto,
        emocion,
    )

    x = torch.as_tensor(
        vector,
        dtype=torch.float32,
        device=DEVICE,
    ).unsqueeze(0)

    with torch.no_grad():
        salida = modelo(x)
        probs = torch.softmax(
            salida,
            dim=1,
    )

    valores: list[float] = [
        float(valor)
        for valor in probs[0]
    ]

    resultado = np.asarray(
        valores,
        dtype=np.float32,
    )

    return resultado


def vector_dl(
    texto: str,
    emocion: str,
) -> NDArray[np.float32]:
    """Alias compatible para el vector de 128 características."""

    return vectorizar_texto(
        texto,
        emocion,
    )
