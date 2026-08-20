"""Flujo guiado para crear ejemplos de entrenamiento mediante voz o texto."""
from __future__ import annotations

from collections.abc import Callable
from typing import Any

from Interaccion.emociones import detectar_emocion
from Interaccion.entrenamiento import agregar_ejemplo, entrenar_modelo


ETIQUETAS: dict[str, int] = {
    "cero": 0,
    "0": 0,
    "explorar": 0,
    "uno": 1,
    "1": 1,
    "acompañar": 1,
    "acompanar": 1,
    "dos": 2,
    "2": 2,
    "calmar": 2,
    "regular": 2,
    "tres": 3,
    "3": 3,
    "acción": 3,
    "accion": 3,
    "paso": 3,
}


def _tipo_desde_voz(texto: str) -> int | None:
    """Convierte una etiqueta expresada por voz en su clase numérica."""
    for palabra in texto.casefold().split():
        etiqueta = ETIQUETAS.get(palabra)

        if etiqueta is not None:
            return etiqueta

    return None


def ejecutar(
    hablar: Callable[[str], Any],
    escuchar: Callable[[], str],
) -> Any:
    """Ejecuta el flujo interactivo de creación de ejemplos."""

    hablar(
        "Modo entrenamiento activado. "
        "Di una frase; después etiqueta: "
        "cero explorar, uno acompañar, dos calmar o tres acción. "
        "Di terminar para entrenar o cancelar para salir."
    )

    while True:
        frase = escuchar().strip()
        comando = frase.casefold()

        if comando in {"cancelar", "salir"}:
            hablar(
                "Modo entrenamiento cancelado. "
                "Los ejemplos guardados se conservan."
            )
            return None

        if comando in {"terminar", "entrenar", "finalizar"}:
            try:
                modelo, metadatos = entrenar_modelo()

                ejemplos = metadatos.get("ejemplos", 0)
                precision = metadatos.get(
                    "precision_entrenamiento",
                    0.0,
                )

                hablar(
                    f"Entrenamiento terminado con "
                    f"{ejemplos} ejemplos. "
                    f"Precisión de entrenamiento: "
                    f"{precision:.0%}."
                )

                return modelo

            except ValueError as error:
                hablar(
                    f"Aún no puedo entrenar: {error}. "
                    "Sigue añadiendo ejemplos o di cancelar."
                )
                continue

        if not frase:
            hablar(
                "No escuché una frase. "
                "Inténtalo otra vez."
            )
            continue

        emocion = detectar_emocion(frase)

        hablar(
            f"Detecté {emocion}. "
            "Ahora di la etiqueta de respuesta: "
            "cero, uno, dos o tres."
        )

        etiqueta = _tipo_desde_voz(
            escuchar()
        )

        if etiqueta is None:
            hablar(
                "No entendí la etiqueta. "
                "El ejemplo no se guardó."
            )
            continue

        total = agregar_ejemplo(
            frase,
            emocion,
            etiqueta,
        )

        hablar(
            f"Ejemplo {total} guardado. "
            "Di otra frase o terminar para entrenar."
        )
