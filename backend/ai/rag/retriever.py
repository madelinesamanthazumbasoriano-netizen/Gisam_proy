class KnowledgeRetriever:
    def __init__(self, index=None): self.index = index
    def search(self, text: str, limit: int = 5):
        if self.index and hasattr(self.index, "search"): return self.index.search(text, limit)
        return []
