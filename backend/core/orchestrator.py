from dataclasses import dataclass
from typing import Any

@dataclass
class Analysis:
    emotion: dict[str, Any]
    topic: dict[str, Any]
    memories: list[dict[str, Any]]
    knowledge: list[dict[str, Any]]
    safety: dict[str, Any]

class GISAMOrchestrator:
    """Pipeline central. Los proveedores son inyectables y pueden sustituirse sin tocar la API."""
    def __init__(self, dl=None, ml=None, memory=None, rag=None, llm=None, safety=None, personality=None):
        self.dl, self.ml, self.memory = dl, ml, memory
        self.rag, self.llm, self.safety, self.personality = rag, llm, safety, personality

    def analyze(self, user_id: str, text: str) -> Analysis:
        emotion = self.dl.predict(text) if self.dl else {"label":"neutral","confidence":0.0}
        topic = self.ml.predict(text) if self.ml else {"label":"general","confidence":0.0}
        memories = self.memory.retrieve(user_id, text) if self.memory else []
        knowledge = self.rag.search(text) if self.rag else []
        safety = self.safety.check(text) if self.safety else {"level":"normal","action":"continue"}
        return Analysis(emotion, topic, memories, knowledge, safety)

    def respond(self, user_id: str, text: str) -> dict[str, Any]:
        text = text.strip()
        if not text:
            raise ValueError("El mensaje no puede estar vacío")
        a = self.analyze(user_id, text)
        if a.safety.get("action") == "safe_protocol":
            answer = a.safety.get("response", "Puedo acompañarte, pero esta situación requiere apoyo humano especializado.")
            provider = "safety"
        elif self.llm:
            context = {"emotion":a.emotion,"topic":a.topic,"memory":a.memories,"knowledge":a.knowledge}
            try:
                answer = self.llm.generate(text, context)
                if not isinstance(answer, str) or not answer.strip():
                    raise RuntimeError("El proveedor devolvió una respuesta vacía")
                provider = "nvidia"
            except Exception:
                answer = "Gracias por contármelo. Estoy aquí para acompañarte mientras procesamos lo que sientes."
                provider = "fallback"
        else:
            answer = "Gracias por contármelo. Estoy procesando lo que me dijiste."
            provider = "fallback"
        if self.personality:
            answer = self.personality.modulate(answer, a.emotion)
        return {"text":answer,"emotion":a.emotion,"topic":a.topic,"provider":provider,"safety":a.safety}
