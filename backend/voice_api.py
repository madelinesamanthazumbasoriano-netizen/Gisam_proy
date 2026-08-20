"""Contrato HTTP para voz.

La implementación concreta puede usar Vosk/Whisper local y pyttsx3,
según las APIs y hardware disponibles.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import APIRouter, File, UploadFile, HTTPException

router = APIRouter(prefix="/voice", tags=["voice"])


@router.get("/health")
def voice_health() -> dict[str, Any]:
    return {
        "stt": "adapter-ready",
        "tts": "adapter-ready",
        "local_first": True,
    }


@router.post("/transcribe")
async def transcribe(audio: UploadFile = File(...)) -> dict[str, Any]:
    # Guardamos temporalmente solo para el adaptador, sin crear entrenamiento automático.
    data = await audio.read()
    if not data:
        raise HTTPException(status_code=400, detail="Audio vacío")
    return {
        "text": None,
        "status": "adapter-ready",
        "detail": "Conecta aquí Vosk/Whisper según la API que elijas.",
    }
