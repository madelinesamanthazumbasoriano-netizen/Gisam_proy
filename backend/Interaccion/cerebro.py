"""Compatibilidad heredada para el orquestador híbrido.

El flujo de producción vive en ``core.pipeline``; este módulo conserva los
imports usados por la interfaz de voz y por integraciones existentes.
"""
from __future__ import annotations

from core.pipeline import PipelineError, ResultadoHibrido, ejecutar_hibrido, ejecutar_hibrido_lote, responder_hibrido
from services.memoria import obtener_historial


def construir_contexto(usuario: str | None, emocion_actual: str, limite: int = 5) -> str:
    """Construye contexto textual de memoria sin efectos secundarios."""
    historial = obtener_historial(usuario, limite=20)
    seleccion = []
    for mensaje, emocion, respuesta in historial:
        if emocion == emocion_actual or len(seleccion) < limite:
            seleccion.append(f"Usuario: {mensaje} ({emocion})\nIA: {respuesta}")
        if len(seleccion) >= limite:
            break
    return "\n".join(seleccion)


__all__ = ["PipelineError", "ResultadoHibrido", "construir_contexto", "ejecutar_hibrido", "ejecutar_hibrido_lote", "responder_hibrido"]
