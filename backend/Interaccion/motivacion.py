estado_interno = {
    "curiosidad": 0.6,
    "aburrimiento": 0.3,
    "necesidad_social": 0.5
}

def actualizar_impulsos():
    estado_interno["aburrimiento"] += 0.01
    estado_interno["curiosidad"] += 0.005

    # límites
    for k in estado_interno:
        estado_interno[k] = max(0, min(1, estado_interno[k]))