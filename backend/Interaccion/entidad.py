from memoria import buscar_similar
try:
    from .motivacion import estado_interno
except ImportError:
    from Interaccion.motivacion import estado_interno

def pensamiento_interno():
    if estado_interno["aburrimiento"] > 0.7:
        return "Estoy aburrido… quiero interactuar"

    if estado_interno["curiosidad"] > 0.7:
        return "Quiero aprender algo nuevo"

    recuerdo = buscar_similar("conversación pasada")
    if recuerdo:
        return f"Recuerdo algo: {recuerdo}"

    return None
