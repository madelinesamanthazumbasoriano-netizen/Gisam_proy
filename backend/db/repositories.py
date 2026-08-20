from sqlalchemy import select
from sqlalchemy.orm import Session
from .models import ChatMessage, UserMemory, KnowledgeDocument, KnowledgeChunk, TrainingSample

class ChatRepository:
    def __init__(self, db: Session): self.db = db
    def add(self, user_id, role, content):
        item = ChatMessage(user_id=user_id, role=role, content=content)
        self.db.add(item); return item
    def history(self, user_id, limit=50):
        return list(self.db.scalars(select(ChatMessage).where(ChatMessage.user_id == user_id).order_by(ChatMessage.created_at.desc()).limit(limit)))

class MemoryRepository:
    def __init__(self, db: Session): self.db = db
    def add(self, user_id, content, memory_type="context", consented=False, embedding=None):
        item=UserMemory(user_id=user_id,content=content,memory_type=memory_type,consented=consented,embedding=embedding)
        self.db.add(item); return item
    def approved(self, user_id, limit=50):
        return list(self.db.scalars(select(UserMemory).where(UserMemory.user_id==user_id, UserMemory.consented==True).order_by(UserMemory.updated_at.desc()).limit(limit)))

class KnowledgeRepository:
    def __init__(self, db: Session): self.db = db
    def add_document(self, **data):
        item=KnowledgeDocument(**data); self.db.add(item); return item
    def add_chunk(self, **data):
        item=KnowledgeChunk(**data); self.db.add(item); return item

class TrainingRepository:
    def __init__(self, db: Session): self.db = db
    def add(self, **data):
        item=TrainingSample(**data); self.db.add(item); return item
    def approved(self, limit=10000):
        return list(self.db.scalars(select(TrainingSample).where(TrainingSample.approved==True, TrainingSample.anonymized==True).limit(limit)))
