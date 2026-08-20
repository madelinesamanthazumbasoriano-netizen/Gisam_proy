from __future__ import annotations
from .ingest import KnowledgeIngestor

class SimpleRAG:
    """Fallback local retriever. Embedding/vector DB can replace this later."""
    def __init__(self, store): self.store=store
    def search(self, query:str, limit:int=5):
        terms={t.casefold() for t in query.split() if len(t)>=4}
        scored=[]
        for item in self.store.approved():
            text=(item.title+" "+item.topic+" "+item.text).casefold()
            score=sum(text.count(t) for t in terms)
            if score: scored.append((score,item))
        scored.sort(key=lambda x:x[0],reverse=True)
        return [{"title":i.title,"topic":i.topic,"source":i.source_url,"text":i.text[:1200],"score":s} for s,i in scored[:limit]]
