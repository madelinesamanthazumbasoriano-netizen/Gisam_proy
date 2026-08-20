"""Respuestas de seguridad y conversación empática."""
from Interaccion.dialogo_social import dialogo

RESPUESTAS = {
    0: "Gracias por contármelo. ¿Qué parte de esta situación te está pesando más ahora?",
    1: "Tiene sentido que te sientas así. Podemos ir paso a paso: ¿qué necesitarías para estar un poco mejor en este momento?",
    2: "Suena muy intenso. Prueba una pausa breve: respira lento cuatro veces y nombra cinco cosas que puedas ver a tu alrededor.",
    3: "Estoy aquí para escucharte. Si te parece, cuéntame qué ocurrió y buscamos una acción pequeña y realista para hoy.",
}
CRISIS_INMEDIATA = ("me voy a matar", "quiero suicidarme", "quitarme la vida", "tengo un plan", "voy a hacerme daño")
CRISIS = CRISIS_INMEDIATA + ("suicid", "matarme", "autolesion", "no quiero vivir", "quiero morir")

def generar_respuesta_empatica(tipo: int, emocion: str, texto: str = "", confianza: float = 0.0) -> str:
    texto_normalizado = texto.lower()
    if any(senal in texto_normalizado for senal in CRISIS_INMEDIATA):
        return ("Siento mucho que estés pasando por esto. Tu seguridad es lo primero: si hay peligro inmediato, "
                "llama ahora a emergencias de tu país o busca a una persona de confianza que esté contigo. "
                "¿Estás en un lugar seguro en este momento?")
    if any(senal in texto_normalizado for senal in CRISIS):
        return ("Gracias por decirlo. No tienes que manejar esto a solas. ¿Estás pensando en hacerte daño ahora "
                "o tienes un plan? Si existe peligro inmediato, llama a emergencias locales o busca compañía presencial.")
    return dialogo.responder(texto, emocion, int(tipo))
