class LLMProvider:
    """Interfaz agnóstica. La API key se queda siempre en backend/.env."""
    def generate(self, text: str, context: dict) -> str:
        raise NotImplementedError
