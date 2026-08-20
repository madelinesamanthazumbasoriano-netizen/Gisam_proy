"""Características acústicas locales con controles de calidad.

Las características de audio no permiten diagnosticar una emoción ni un trastorno.
Esta señal solo se usa como apoyo cuando es clara y estable.
"""
from __future__ import annotations

import io
import wave
from typing import Any

import numpy as np
from numpy.typing import NDArray


AudioMuestras = NDArray[np.float32]


def _tono_autocorrelacion(
    muestras: AudioMuestras,
    tasa: int,
) -> float:
    """Estima la frecuencia fundamental (F0) mediante autocorrelación."""
    if tasa <= 0 or muestras.size == 0:
        return 0.0

    # Reducir la frecuencia de muestreo para limitar el coste computacional.
    factor = max(1, tasa // 8_000)
    tasa_reducida = tasa // factor

    muestras_reducidas: AudioMuestras = np.asarray(
        muestras[::factor],
        dtype=np.float32,
    )

    limite_muestras = min(
        muestras_reducidas.size,
        int(tasa_reducida * 0.8),
    )

    ventana: AudioMuestras = np.asarray(
        muestras_reducidas[:limite_muestras],
        dtype=np.float32,
    )

    if ventana.size < tasa_reducida // 2:
        return 0.0

    ventana = np.asarray(
        ventana - np.float32(np.mean(ventana)),
        dtype=np.float32,
    )

    desviacion = float(np.std(ventana))

    if desviacion < 0.003:
        return 0.0

    # FFT para calcular la autocorrelación de forma eficiente.
    tam_fft = 1 << (2 * ventana.size - 1).bit_length()

    espectro = np.fft.rfft(
        ventana,
        tam_fft,
    )

    correlacion_completa = np.fft.irfft(
        espectro * np.conj(espectro),
        tam_fft,
    )

    correlacion = np.asarray(
        correlacion_completa[: ventana.size],
        dtype=np.float64,
    )

    # Rango aproximado de frecuencia fundamental: 75 Hz - 350 Hz.
    minimo = max(
        1,
        int(tasa_reducida / 350),
    )

    maximo = min(
        ventana.size - 1,
        int(tasa_reducida / 75),
    )

    if minimo >= maximo:
        return 0.0

    segmento = correlacion[minimo:maximo]

    if segmento.size == 0:
        return 0.0

    retardo = minimo + int(
        np.argmax(segmento)
    )

    if retardo <= 0:
        return 0.0

    return float(
        tasa_reducida / retardo
    )


def analizar_audio(
    audio: Any,
) -> dict[str, object]:
    """Analiza características acústicas básicas de una muestra de audio.

    La función devuelve señales auxiliares de emoción y no realiza diagnósticos.
    """
    salida: dict[str, object] = {
        "emocion": "neutral",
        "confianza": 0.0,
        "valida": False,
        "duracion": 0.0,
        "energia": 0.0,
        "tono_hz": 0.0,
        "fuente": "acustica_local",
    }

    if audio is None:
        return salida

    try:
        datos_wav = audio.get_wav_data()

        if not datos_wav:
            return salida

        with wave.open(
            io.BytesIO(datos_wav),
            "rb",
        ) as wav:
            canales = wav.getnchannels()
            ancho = wav.getsampwidth()
            tasa = wav.getframerate()
            n_frames = wav.getnframes()

            if (
                canales <= 0
                or ancho != 2
                or tasa < 8_000
                or n_frames <= 0
            ):
                return salida

            datos = wav.readframes(n_frames)

        # Convertir directamente el audio PCM a float32.
        muestras: AudioMuestras = np.asarray(
            np.frombuffer(
                datos,
                dtype=np.int16,
            ),
            dtype=np.float32,
        )

        if muestras.size == 0:
            return salida

        # Convertir audio estéreo/multicanal a mono.
        if canales > 1:
            muestras = np.asarray(
                muestras.reshape(
                    -1,
                    canales,
                ).mean(
                    axis=1,
                ),
                dtype=np.float32,
            )

        # Normalizar PCM de 16 bits al rango aproximado [-1, 1].
        muestras = np.asarray(
            muestras / np.float32(32768.0),
            dtype=np.float32,
        )

        # Duración total del audio.
        duracion: float = float(
            muestras.size / tasa
        )

        # Energía RMS de la señal.
        cuadrados: AudioMuestras = np.asarray(
            np.square(muestras),
            dtype=np.float32,
        )

        energia: float = float(
            np.sqrt(
                np.mean(cuadrados)
            )
        )

        # Pico máximo de amplitud.
        absolutos: AudioMuestras = np.asarray(
            np.abs(muestras),
            dtype=np.float32,
        )

        pico: float = float(
            np.max(absolutos)
        )

        # Estimación de frecuencia fundamental.
        tono: float = _tono_autocorrelacion(
            muestras,
            tasa,
        )

        salida.update(
            {
                "duracion": round(
                    duracion,
                    2,
                ),
                "energia": round(
                    energia,
                    5,
                ),
                "tono_hz": round(
                    tono,
                    1,
                ),
            }
        )

        # Rechazar silencio, clipping, audio demasiado corto
        # o frecuencias fuera del rango de voz esperado.
        if not (
            0.45 <= duracion <= 15.0
            and energia >= 0.008
            and pico <= 0.98
            and 75.0 <= tono <= 350.0
        ):
            return salida

        salida["valida"] = True

        # Reglas conservadoras.
        # Estas señales son indicios acústicos, no diagnósticos.
        if energia >= 0.10 and tono >= 190:
            salida.update(
                {
                    "emocion": "enojo",
                    "confianza": 0.62,
                }
            )

        elif energia <= 0.025 and tono <= 150:
            salida.update(
                {
                    "emocion": "tristeza",
                    "confianza": 0.60,
                }
            )

        elif energia >= 0.065 and tono >= 210:
            salida.update(
                {
                    "emocion": "felicidad",
                    "confianza": 0.60,
                }
            )

    except (
        AttributeError,
        TypeError,
        ValueError,
        OverflowError,
        wave.Error,
    ):
        # El análisis acústico nunca debe interrumpir
        # el flujo principal de la aplicación.
        return salida

    return salida
