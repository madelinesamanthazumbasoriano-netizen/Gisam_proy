"""Entrada y salida de voz local.

El reconocimiento puede utilizar Google cuando el modo está configurado
como online. La síntesis de voz y el procesamiento Vosk son locales.
"""

from __future__ import annotations

import json
from typing import Any, cast

import config
import importlib

from Interaccion.emocion_voz import analizar_audio
from core.modos import modo_activo


_ultima_emocion_voz: dict[str, object] = {
    "emocion": "neutral",
    "confianza": 0.0,
    "valida": False,
}


_modelo_vosk: Any = None
_engine: Any = None


try:
    import speech_recognition as sr
except ImportError:
    sr = None


_recognizer: Any = (
    sr.Recognizer()
    if sr is not None
    else None
)


if _recognizer is not None:
    _recognizer.dynamic_energy_threshold = True
    _recognizer.pause_threshold = 0.8


def _obtener_engine() -> Any:
    """Obtiene o inicializa el motor local de texto a voz."""
    global _engine

    if _engine is not None:
        return _engine

    try:
        modulo: Any =importlib.import_module(
            "pyttsx3"
        )

        motor: Any = modulo.init()

        motor.setProperty(
            "rate",
            170,
        )

        _engine = motor

    except (RuntimeError, OSError):
        _engine = None

    return _engine


def _obtener_modelo_vosk() -> Any:
    """Carga el modelo Vosk local cuando está disponible."""
    global _modelo_vosk

    if _modelo_vosk is not None:
        return _modelo_vosk

    if not config.VOSK_MODEL_PATH.is_dir():
        return None

    try:
        from vosk import Model

        _modelo_vosk = Model(
            str(config.VOSK_MODEL_PATH)
        )

    except ImportError:
        _modelo_vosk = None

    return _modelo_vosk


def hablar(texto: str) -> None:
    """Reproduce texto utilizando síntesis de voz local."""
    print("IA:", texto)

    motor = _obtener_engine()

    if motor is None:
        return

    motor.say(texto)
    motor.runAndWait()


def obtener_ultima_emocion_voz() -> dict[str, object]:
    """Devuelve la última emoción detectada en el audio."""
    return dict(_ultima_emocion_voz)


def _transcribir_local(audio: Any) -> str:
    """Transcribe audio utilizando Vosk localmente."""
    modelo = _obtener_modelo_vosk()

    if modelo is None:
        return ""

    try:
        from vosk import KaldiRecognizer
    except ImportError:
        return ""

    reconocedor = cast(
        Any,
        KaldiRecognizer(
            modelo,
            16_000,
        ),
    )

    datos_audio: bytes = audio.get_raw_data(
        convert_rate=16_000,
        convert_width=2,
    )

    reconocido: bool = bool(
        reconocedor.AcceptWaveform(
            datos_audio
        )
    )

    if not reconocido:
        return ""

    resultado_json: str = str(
        reconocedor.FinalResult()
    )

    try:
        objeto: object = json.loads(
            resultado_json
        )
    except json.JSONDecodeError:
        return ""

    if not isinstance(objeto, dict):
        return ""

    datos: dict[str, Any] = cast(
        dict[str, Any],
        objeto,
    )

    texto = datos.get(
        "text",
        "",
    )

    if not isinstance(texto, str):
        return ""

    return texto.strip().casefold()


def escuchar() -> str:
    """Escucha al usuario y devuelve el texto reconocido."""
    global _ultima_emocion_voz

    modelo = _obtener_modelo_vosk()
    modo = modo_activo()

    if (
        sr is None
        or _recognizer is None
        or (
            modo == "offline"
            and modelo is None
        )
    ):
        if (
            sr is not None
            and modo == "offline"
            and modelo is None
        ):
            print(
                "Reconocimiento por micrófono "
                "desactivado: falta el modelo "
                "local Vosk en models/vosk-es."
            )

        return input(
            "Tú: "
        ).strip().lower()

    try:
        with sr.Microphone() as source:
            print(
                "Escuchando "
                f"(modo {modo})..."
            )

            _recognizer.adjust_for_ambient_noise(
                source,
                duration=0.7,
            )

            audio = _recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=10,
            )

        _ultima_emocion_voz = analizar_audio(
            audio
        )

        texto = ""

        if modo == "online":
            try:
                texto = (
                    _recognizer
                    .recognize_google(
                        audio,
                        language="es-ES",
                    )
                    .lower()
                )

            except (
                sr.UnknownValueError,
                sr.RequestError,
            ):
                texto = _transcribir_local(
                    audio
                )

        else:
            texto = _transcribir_local(
                audio
            )

        if texto:
            print(
                "Tú:",
                texto,
            )

            return texto

        print(
            "No hay modelo Vosk local; "
            "escribe tu mensaje para continuar."
        )

        return input(
            "Tú: "
        ).strip().lower()

    except (
        sr.WaitTimeoutError,
        OSError,
        ValueError,
        json.JSONDecodeError,
    ):
        print(
            "No se pudo capturar audio."
        )

        return ""