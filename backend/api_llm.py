"""Cliente del LLM de NVIDIA para el chat de GISAM.

La clave nunca sale del backend: Flutter solo conversa con ``POST /chat``.
NVIDIA NIM expone una API compatible con Chat Completions.
"""
from __future__ import annotations

import json
import os
import urllib.error
import urllib.request

NVIDIA_API_URL = "https://integrate.api.nvidia.com/v1/chat/completions"
NEMOTRON_MODEL = "nvidia/nemotron-3.5-lightning-30b-a3b"


def llm_disponible() -> bool:
    """Indica si el backend tiene una credencial de NVIDIA configurada."""
    return bool(os.getenv("NVIDIA_API_KEY", "").strip())


def llm_configuracion() -> dict[str, str | bool]:
    return {
        "provider": "nvidia",
        "model": os.getenv("GISAM_LLM_MODEL", NEMOTRON_MODEL),
        "available": llm_disponible(),
    }


def generar_con_llm(
    *,
    texto: str,
    emocion: str,
    contexto: list[dict[str, str]],
    contexto_extra: dict[str, object] | None = None,
) -> str | None:
    api_key = os.getenv("NVIDIA_API_KEY", "").strip()
    if not api_key:
        return None

    system = (
        "Eres GISAM, un asistente de acompañamiento general que responde en "
        "español con calidez y de forma breve. No diagnostiques ni sustituyas "
        "a profesionales. No inventes datos. Ante riesgo de autolesión, anima "
        "a buscar ayuda inmediata y respeta el protocolo de seguridad."
    )
    history = [
        {
            "message": item.get("texto", ""),
            "emotion": item.get("emocion", ""),
            "response": item.get("respuesta", ""),
        }
        for item in contexto[-8:]
    ]
    body = {
        "model": os.getenv("GISAM_LLM_MODEL", NEMOTRON_MODEL),
        "messages": [
            {"role": "system", "content": system},
            {
                "role": "user",
                "content": json.dumps(
                    {
                        "message": texto,
                        "detected_emotion": emocion,
                        "history": history,
                        "authorized_context": contexto_extra or {},
                    },
                    ensure_ascii=False,
                ),
            },
        ],
        "temperature": 0.7,
        "max_tokens": 500,
        "stream": False,
    }
    request = urllib.request.Request(
        os.getenv("GISAM_NVIDIA_API_URL", NVIDIA_API_URL),
        data=json.dumps(body).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            data = json.load(response)
        content = data["choices"][0]["message"].get("content", "")
        if isinstance(content, list):
            content = "".join(
                part.get("text", "") for part in content if isinstance(part, dict)
            )
        return content.strip() or None
    except (KeyError, IndexError, TypeError, ValueError, urllib.error.URLError):
        # La respuesta segura del pipeline sigue disponible si NVIDIA falla.
        return None
