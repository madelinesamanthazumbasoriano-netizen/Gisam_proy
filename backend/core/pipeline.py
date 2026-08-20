"""Orquestador principal del flujo híbrido EVA/GISAM.

El módulo no inicia hardware ni guarda conversaciones: recibe dependencias ya
creadas y devuelve un resultado serializable, apto para API, cola o frontend.
"""
from __future__ import annotations

from dataclasses import dataclass
import logging
from typing import Any, Sequence

import numpy as np
from numpy.typing import NDArray

from core.fusion import fusionar_predicciones
from core.inference import inferir_dl, inferir_ml
from core.response import generar_respuesta
from models.dl_model import ModeloDL, cargar_modelo_dl
from models.ml_model import ModeloML, extraer_features
from services.emociones import combinar_emociones


class PipelineError(RuntimeError):
    """Error contextualizado del flujo de inferencia."""


@dataclass(frozen=True)
class ResultadoHibrido:
    emocion: str
    confianza_emocion: float
    tipo_respuesta: int
    prediccion_ml: NDArray[np.float64]
    prediccion_dl: NDArray[np.float64]
    prediccion_final: NDArray[np.float64]
    respuesta: str

    def a_dict(self) -> dict[str, Any]:
        """Representación JSON-safe para una futura API o frontend."""
        return {
            "emocion": self.emocion,
            "confianza_emocion": self.confianza_emocion,
            "tipo_respuesta": self.tipo_respuesta,
            "prediccion_ml": self.prediccion_ml.tolist(),
            "prediccion_dl": self.prediccion_dl.tolist(),
            "prediccion_final": self.prediccion_final.tolist(),
            "respuesta": self.respuesta,
        }


def ejecutar_hibrido(
    texto: str,
    modelo_dl: ModeloDL,
    modelo_ml: ModeloML | None = None,
    *,
    rostro: dict[str, Any] | None = None,
    voz: dict[str, Any] | None = None,
    alpha: float = 0.5,
    logger: logging.Logger | None = None,
) -> ResultadoHibrido:
    """Ejecuta el flujo texto → emoción → ML/DL → fusión → respuesta."""
    if not texto.strip():
        raise PipelineError("texto no puede estar vacío")
        
    try:
        emocion, confianza = combinar_emociones(texto, rostro, voz)
        features = extraer_features(texto, emocion)
        prediccion_ml = inferir_ml(features, modelo_ml)

        # Los pesos no entrenados no aportan información y se aíslan del resultado.
        modelo_dl_actual = modelo_dl
        if not getattr(modelo_dl_actual, "entrenado", False):
            # Permite que el entrenador autónomo active un modelo nuevo
            # sin reiniciar la conversación.
            modelo_recargado = cargar_modelo_dl()
            if getattr(modelo_recargado, "entrenado", False):
                modelo_dl_actual = modelo_recargado

        if getattr(modelo_dl_actual, "entrenado", False):
            prediccion_dl = inferir_dl(modelo_dl_actual, texto, emocion)
        else:
            prediccion_dl = prediccion_ml.copy()

        prediccion_final = fusionar_predicciones(prediccion_ml, prediccion_dl, alpha=alpha)
        tipo = int(np.argmax(prediccion_final))
        respuesta = generar_respuesta(tipo, emocion, texto, confianza)
        resultado = ResultadoHibrido(
            emocion=emocion,
            confianza_emocion=float(confianza),
            tipo_respuesta=tipo,
            prediccion_ml=prediccion_ml,
            prediccion_dl=prediccion_dl,
            prediccion_final=prediccion_final,
            respuesta=respuesta,
        )
        if logger:
            logger.debug("Inferencia híbrida completada: emoción=%s tipo=%s", emocion, tipo)
        return resultado
    except (TypeError, ValueError, RuntimeError) as error:
        if logger:
            logger.exception("Falló la inferencia híbrida")
        raise PipelineError("No fue posible completar la inferencia híbrida") from error


def responder_hibrido(
    texto: str,
    modelo_dl: ModeloDL,
    modelo_ml: ModeloML | None = None,
    usuario: str | None = None,
    rostro: dict[str, Any] | None = None,
    voz: dict[str, Any] | None = None,
    *,
    logger: logging.Logger | None = None,
) -> str:
    """Interfaz compatible que devuelve únicamente la respuesta conversacional."""
    del usuario  # Reservado para memoria/contexto sin alterar la firma pública.
    return ejecutar_hibrido(texto, modelo_dl, modelo_ml, rostro=rostro, voz=voz, logger=logger).respuesta


def ejecutar_hibrido_lote(
    textos: Sequence[str],
    modelo_dl: ModeloDL,
    modelo_ml: ModeloML | None = None,
    *,
    logger: logging.Logger | None = None,
) -> list[ResultadoHibrido]:
    """Interfaz de lote compatible con colas y APIs asíncronas futuras.

    La generación conversacional se mantiene por elemento para preservar estado y
    seguridad; la firma evita que consumidores cambien al crecer el sistema.
    """
    return [ejecutar_hibrido(texto, modelo_dl, modelo_ml, logger=logger) for texto in textos]
