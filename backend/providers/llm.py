"""Adaptador único de NVIDIA Nemotron para los orquestadores de GISAM."""
from __future__ import annotations

from typing import Any

from api_llm import generar_con_llm, llm_disponible


class NvidiaNemotronLLM:
    """Expone Nemotron con la interfaz que consume ``GISAMOrchestrator``."""

    def generate(self, text: str, context: dict[str, Any]) -> str:
        if not llm_disponible():
            raise RuntimeError("NVIDIA_API_KEY no está configurada")

        emotion = context.get("emotion", {})
        emotion_label = (
            emotion.get("label", "neutral")
            if isinstance(emotion, dict)
            else "neutral"
        )
        response = generar_con_llm(
            texto=text,
            emocion=str(emotion_label),
            contexto=[],
            contexto_extra=context,
        )
        if not response:
            raise RuntimeError("NVIDIA Nemotron no devolvió una respuesta válida")
        return response


# Nombre conservado para integraciones heredadas. Ya no configura OpenAI.
OpenAICompatibleLLM = NvidiaNemotronLLM
