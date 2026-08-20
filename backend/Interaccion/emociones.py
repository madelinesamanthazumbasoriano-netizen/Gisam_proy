"""Detección multimodal conservadora; no diagnostica salud mental."""
from __future__ import annotations

import re
from typing import Any


EMOCIONES = (
    "neutral",
    "ansiedad",
    "tristeza",
    "enojo",
    "felicidad",
)


PATRONES: dict[str, tuple[str, ...]] = {
    "ansiedad": (
        "ansioso",
        "ansiosa",
        "ansiedad",
        "nervioso",
        "nerviosa",
        "preocupado",
        "preocupada",
        "pánico",
        "panico",
        "miedo",
    ),
    "tristeza": (
        "triste",
        "tristeza",
        "deprimido",
        "deprimida",
        "solo",
        "sola",
        "vacío",
        "vacio",
        "llorar",
        "desanimado",
    ),
    "enojo": (
        "enojado",
        "enojada",
        "furioso",
        "furiosa",
        "molesto",
        "molesta",
        "rabia",
        "odio",
        "irritado",
    ),
    "felicidad": (
        "feliz",
        "contento",
        "contenta",
        "genial",
        "alegre",
        "emocionado",
        "emocionada",
    ),
}


def puntuar_texto(texto: str) -> dict[str, float]:
    """Cuenta palabras completas; evita falsos positivos como ``mal`` en ``normal``."""

    palabras = re.findall(
        r"[a-záéíóúüñ]+",
        (texto or "").casefold(),
    )

    puntajes: dict[str, float] = {
        emocion: 0.0
        for emocion in EMOCIONES
    }

    for emocion, claves in PATRONES.items():
        puntajes[emocion] = min(
            1.0,
            sum(
                palabra in claves
                for palabra in palabras
            ) / 2,
        )

    puntajes["neutral"] = (
        0.20
        if max(puntajes.values()) == 0
        else 0.0
    )

    return puntajes


def detectar_emocion(texto: str) -> str:
    """Detecta la emoción predominante a partir del texto."""

    puntajes = puntuar_texto(texto)

    return max(
        puntajes,
        key=lambda k: puntajes[k],
    )


def combinar_emociones(
    texto: str,
    rostro: dict[str, Any] | None = None,
    voz: dict[str, Any] | None = None,
) -> tuple[str, float]:
    """Fusiona fuentes válidas, sin asignar una emoción ante evidencia débil."""

    puntajes: dict[str, float] = {
        emocion: 0.0
        for emocion in EMOCIONES
    }

    texto_scores = puntuar_texto(texto)

    for emocion, valor in texto_scores.items():
        puntajes[emocion] += valor * 0.70

    # La cámara y la voz son indicios, no una prueba del estado psicológico.
    for lectura, peso in (
        (rostro, 0.25),
        (voz, 0.15),
    ):
        if not lectura or not lectura.get("valida", False):
            continue

        emocion = str(
            lectura.get(
                "emocion",
                "neutral",
            )
        )

        confianza = float(
            lectura.get(
                "confianza",
                0.0,
            )
        )

        if (
            emocion in puntajes
            and confianza >= 0.60
        ):
            puntajes[emocion] += (
                min(confianza, 1.0)
                * peso
            )

    emocion = max(
        puntajes,
        key=lambda k: puntajes[k],
    )

    evidencia = puntajes[emocion]

    # Para no convertir una señal aislada y tenue
    # en una afirmación emocional.
    if (
        emocion != "neutral"
        and evidencia < 0.20
    ):
        return "neutral", evidencia

    return emocion, min(1.0, evidencia)