"""Selección segura de modalidad local, conectada o automática."""
from __future__ import annotations

from typing import Callable
import socket
import time
import config

_ultimo_estado: tuple[float, bool] = (0.0, False)

def hay_internet(timeout: float = 0.8) -> bool:
    """Comprueba una ruta de red sin enviar conversaciones ni credenciales."""
    global _ultimo_estado
    ahora = time.monotonic()
    if ahora - _ultimo_estado[0] < 5:
        return _ultimo_estado[1]
    try:
        with socket.create_connection((config.HOST_COMPROBACION_RED, config.PUERTO_COMPROBACION_RED), timeout=timeout):
            disponible = True
    except OSError:
        disponible = False
    _ultimo_estado = (ahora, disponible)
    return disponible

def modo_activo(comprobador: Callable[[], bool]= hay_internet) -> str:
    modo = config.MODO_OPERACION.casefold()
    if modo not in {"offline", "online", "auto"}:
        raise ValueError("MODO_OPERACION debe ser offline, online o auto")
    if modo == "offline":
        return "offline"
    # Incluso en modo online se protege la conversación si la red desaparece.
    if comprobador():
        return "online"
    return "offline"


def descripcion_modo() -> str:
    activo = modo_activo()
    if activo == "online":
        return "con conexión"
    return "local sin conexión"
