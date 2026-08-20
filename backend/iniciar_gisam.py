"""Arranque común para las variantes con Internet, sin Internet y automática."""
from __future__ import annotations

import config
import threading


def iniciar(modo: str) -> None:
    if modo not in {"offline", "online", "auto"}:
        raise ValueError("Modo inválido")
    config.MODO_OPERACION = modo
    # Se importa después de configurar el modo para que cada variante sea coherente.
    import main
    from Conocimiento_Datos.aprendizaje_autonomo import iniciar_aprendizaje_autonomo

    if main.loop_entidad is not None:
        threading.Thread(target=main.loop_entidad, daemon=True).start()
    if modo != "offline":
        iniciar_aprendizaje_autonomo()
    main.main()
