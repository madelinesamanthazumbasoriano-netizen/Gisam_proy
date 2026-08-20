"""Generador local de diálogo empático basado en el contenido de la charla."""
from __future__ import annotations

import re
from collections import deque
from Conocimiento_Datos.aprendizaje_social import mejor_estrategia, registrar_respuesta

PALABRAS_VACIAS = {"que", "para", "como", "porque", "pero", "esto", "esta", "estoy", "tengo", "sobre", "muy", "mucho", "con", "una", "uno", "las", "los", "del", "por", "me", "mi", "tu", "es", "siento", "preocupa", "preocupado", "preocupada", "triste", "ansioso", "ansiosa"}

class DialogoSocial:
    def __init__(self) -> None:
        self.temas: deque[str] = deque(maxlen=5)
        self.respuestas: deque[str] = deque(maxlen=6)
        self.turno = 0

    def _fragmento(self, texto: str) -> str:
        limpio = " ".join(texto.strip().split())
        if len(limpio) > 115:
            limpio = limpio[:112].rsplit(" ", 1)[0] + "…"
        return limpio or "eso"

    def _tema(self, texto: str) -> str:
        palabras = re.findall(r"[a-záéíóúüñ]{3,}", texto.casefold())
        claves = [p for p in palabras if p not in PALABRAS_VACIAS]
        if claves:
            tema = " ".join(claves[:5])
            self.temas.append(tema)
            return tema
        return self.temas[-1] if self.temas else "esta situación"

    def _elegir(self, opciones: tuple[str, ...]) -> str:
        opcion = opciones[self.turno % len(opciones)]
        self.turno += 1
        return opcion

    def responder(self, texto: str, emocion: str, tipo: int) -> str:
        normalizado = texto.casefold().strip()
        fragmento, tema = self._fragmento(texto), self._tema(texto)
        estrategia = mejor_estrategia(emocion)

        if re.search(r"\b(hola|buenas|hey)\b", normalizado):
            respuesta = self._elegir((
                "¡Hola! Qué gusto leerte. ¿Cómo va tu día de verdad?",
                "Hola. Estoy aquí contigo; ¿qué tienes en mente hoy?",
            ))
        elif "gracias" in normalizado:
            respuesta = "De nada. Me alegra poder acompañarte con esto. ¿Quieres seguir con " + tema + " o cambiar de tema?"
        elif "?" in texto:
            respuesta = "Sobre “" + fragmento + "”: para darte una respuesta que te sirva, ¿qué parte te importa más resolver ahora?"
        elif emocion == "ansiedad":
            inicio = self._elegir((
                "Al leerte decir “" + fragmento + "”, entiendo por qué tu cabeza se queda dando vueltas con eso.",
                "Gracias por decirlo así de claro: “" + fragmento + "”. Suena agotador cargarlo solo.",
            ))
            cierre = ("Elige una cosa concreta que sí puedas hacer hoy; ¿cuál sería la más pequeña?"
                      if estrategia == "paso_pequeno" else
                      "¿Cuál es el pensamiento que vuelve una y otra vez cuando piensas en " + tema + "?")
            respuesta = inicio + " " + cierre
        elif emocion == "tristeza":
            inicio = self._elegir((
                "Siento que estés atravesando “" + fragmento + "”.",
                "Lo que cuentas —“" + fragmento + "”— merece ser escuchado con calma.",
            ))
            cierre = ("Por ahora, ¿qué gesto amable contigo mismo podría hacer este momento un poco menos pesado?"
                      if estrategia == "paso_pequeno" else
                      "¿Qué ha sido lo que más te ha dolido de todo esto?")
            respuesta = inicio + " " + cierre
        elif emocion == "enojo":
            respuesta = self._elegir((
                "Entiendo que “" + fragmento + "” te haya encendido. Antes de responder o decidir algo, ¿qué límite sientes que se cruzó?",
                "Tiene sentido que reacciones ante “" + fragmento + "”. ¿Qué necesitarías decir o pedir para cuidarte mejor?",
            ))
        elif emocion == "felicidad":
            respuesta = self._elegir((
                "Me encanta leerte así: “" + fragmento + "”. ¿Qué fue lo que hizo especial ese momento?",
                "Qué buena noticia lo de “" + fragmento + "”. Cuéntame, ¿con quién te gustaría compartirlo?",
            ))
        else:
            respuesta = self._elegir((
                "Cuando dices “" + fragmento + "”, ¿qué parte quisieras que no pasara por alto?",
                "Gracias por traer “" + fragmento + "” a la conversación. ¿Qué te gustaría obtener de hablarlo ahora?",
            ))

        if respuesta in self.respuestas:
            respuesta = "Me quedé pensando en “" + fragmento + "”. Si tuvieras que describir lo que necesitas con una palabra, ¿cuál sería?"
        self.respuestas.append(respuesta)
        registrar_respuesta(emocion, estrategia)
        return respuesta

dialogo = DialogoSocial()
