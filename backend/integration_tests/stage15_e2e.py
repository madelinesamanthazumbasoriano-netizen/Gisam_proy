"""Pruebas de contrato extremo a extremo para GISAM en staging.
No necesitan claves reales: usan dobles de prueba para verificar el cableado.
"""
from dataclasses import dataclass
from core.orchestrator import GISAMOrchestrator

@dataclass
class StubDL:
    def predict(self, text): return {"label":"neutral","confidence":0.91}

@dataclass
class StubML:
    def predict(self, text): return {"label":"autocuidado","confidence":0.88}

class StubMemory:
    def retrieve(self, user_id, text): return [{"user_id": user_id, "text":"recuerdo autorizado"}]

class StubRAG:
    def search(self, text): return [{"source":"fuente-test","content":"contenido autorizado"}]

class StubSafety:
    def check(self, text): return {"level":"normal","action":"continue"}

class StubLLM:
    def generate(self, text, context): return f"Respuesta de prueba para: {text}"

class StubPersonality:
    def modulate(self, answer, emotion): return answer

def build():
    return GISAMOrchestrator(StubDL(), StubML(), StubMemory(), StubRAG(), StubLLM(), StubSafety(), StubPersonality())

def test_full_pipeline():
    result = build().respond("user-a", "Necesito hablar")
    assert result["provider"] == "llm"
    assert result["emotion"]["label"] == "neutral"
    assert result["topic"]["label"] == "autocuidado"
    assert result["safety"]["action"] == "continue"

def test_memory_is_scoped_by_user():
    engine = build()
    a = engine.analyze("user-a", "hola")
    b = engine.analyze("user-b", "hola")
    assert a.memories[0]["user_id"] == "user-a"
    assert b.memories[0]["user_id"] == "user-b"
    assert a.memories[0]["user_id"] != b.memories[0]["user_id"]
