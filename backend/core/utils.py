# utils.py

from typing import Any


def detectar_emocion(texto: Any):
    texto = texto.lower()
    if "triste" in texto:
        return "tristeza"
    if "ansioso" in texto:
        return "ansiedad"
    if "enojado" in texto:
        return "enojo"
    return "neutral"

def detectar_cognicion(texto: Any):
    if "siempre" in texto:
        return "sobregeneralizacion"
    return "normal"

def vectorizar(texto: Any, emocion: Any, cognicion:Any):
    return [
        len(texto) / 100,
        hash(emocion) % 10 / 10,
        hash(cognicion) % 10 / 10
    ]