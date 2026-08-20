from dataclasses import dataclass, asdict
from datetime import datetime, timezone
import hashlib

@dataclass
class KnowledgeItem:
    source_id: str
    title: str
    author: str = ""
    license: str = ""
    source_url: str = ""
    topic: str = "general"
    text: str = ""
    approved: bool = False
    content_hash: str = ""
    created_at: str = ""

    def finalize(self):
        self.text = " ".join(self.text.split())
        self.content_hash = hashlib.sha256(self.text.encode("utf-8")).hexdigest()
        self.created_at = self.created_at or datetime.now(timezone.utc).isoformat()
        return self

    def to_dict(self):
        return asdict(self)
