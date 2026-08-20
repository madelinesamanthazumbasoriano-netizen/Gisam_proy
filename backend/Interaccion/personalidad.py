"""Sistema de personalidad dinámica de GISAM."""

from __future__ import annotations


estado: dict[str, float] = {
    "humor": 0.5,
    "energia": 0.5,
    "sarcasmo": 0.2,
}


def limitar(valor: float) -> float:
    """Mantiene un valor dentro del rango 0.0 - 1.0."""
    return max(0.0, min(1.0, valor))


def actualizar_personalidad(
    emocion: str,
) -> None:
    """Actualiza el estado de personalidad según la emoción detectada."""

    if emocion == "feliz":
        estado["humor"] += 0.05
        estado["energia"] += 0.02

    elif emocion == "triste":
        estado["humor"] -= 0.05
        estado["energia"] -= 0.02

    elif emocion == "enojo":
        estado["humor"] -= 0.03
        estado["energia"] += 0.03

    elif emocion == "ansiedad":
        estado["energia"] -= 0.04

    estado["humor"] = limitar(
        estado["humor"]
    )

    estado["energia"] = limitar(
        estado["energia"]
    )

    estado["sarcasmo"] = limitar(
        estado["sarcasmo"]
    )


def modular_respuesta(
    respuesta: str,
) -> str:
    """Modifica ligeramente la respuesta según la personalidad."""

    humor = estado["humor"]
    energia = estado["energia"]
    sarcasmo = estado["sarcasmo"]

    if humor > 0.7 and energia > 0.5:
        return respuesta + " 😄"

    if humor < 0.3:
        return respuesta + " ..."

    if sarcasmo > 0.7:
        return respuesta + " 😏"

    return respuesta