class SafetyGate:
    """Capa inicial conservadora. No diagnostica y no sustituye atención profesional."""
    def check(self, text: str):
        t = text.casefold()
        risk_terms = ("suicid", "matarme", "hacerme daño", "autoles", "no quiero vivir")
        if any(x in t for x in risk_terms):
            return {"level":"high","action":"safe_protocol",
                    "response":"Siento que estés pasando por algo tan difícil. GISAM no puede atender una emergencia. Busca ahora mismo a un adulto o profesional de confianza y utiliza los servicios de emergencia de tu localidad si existe peligro inmediato."}
        return {"level":"normal","action":"continue"}
