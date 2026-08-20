"""Frontera de generación de respuestas para API o frontend."""
from __future__ import annotations

from respuestas import generar_respuesta_empatica


def generar_respuesta(tipo: int, emocion: str, texto: str, confianza: float) -> str:
    return generar_respuesta_empatica(tipo, emocion, texto, confianza)
