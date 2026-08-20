from __future__ import annotations
import json
from pathlib import Path
from .schema import KnowledgeItem

ALLOWED_LICENSE_HINTS = ("public domain", "cc0", "cc by", "cc-by", "cc by-sa", "open access")

class KnowledgeIngestor:
    def __init__(self, out_file: str | Path):
        self.out_file = Path(out_file)
        self.out_file.parent.mkdir(parents=True, exist_ok=True)

    def load(self) -> list[KnowledgeItem]:
        if not self.out_file.exists(): return []
        data=json.loads(self.out_file.read_text(encoding="utf-8"))
        return [KnowledgeItem(**x) for x in data]

    def add(self, item: KnowledgeItem, require_approval=True) -> KnowledgeItem:
        item.finalize()
        if require_approval and not item.approved:
            item.approved=False
        items=self.load()
        items=[x for x in items if x.content_hash != item.content_hash]
        items.append(item)
        self.out_file.write_text(json.dumps([x.to_dict() for x in items],ensure_ascii=False,indent=2),encoding="utf-8")
        return item

    def approved(self) -> list[KnowledgeItem]:
        return [x for x in self.load() if x.approved]
