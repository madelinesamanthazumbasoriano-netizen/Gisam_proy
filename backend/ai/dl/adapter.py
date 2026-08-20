class DLAdapter:
    def __init__(self, model=None): self.model = model
    def predict(self, text: str):
        if self.model and hasattr(self.model, "predict"): return self.model.predict(text)
        return {"label":"neutral","confidence":0.0}
