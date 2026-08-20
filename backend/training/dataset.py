from __future__ import annotations
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
import hashlib, json

@dataclass
class TrainingExample:
    text: str
    label: str
    task: str = "emotion"
    source: str = "curated"
    approved: bool = False
    anonymized: bool = False
    license: str = ""

    def valid(self):
        return bool(self.text.strip() and self.label.strip() and self.approved and self.anonymized)

class DatasetBuilder:
    def __init__(self, path): self.path=path
    def build(self, examples):
        clean=[]; seen=set()
        for e in examples:
            e.text=" ".join(e.text.split())
            h=hashlib.sha256((e.task+"|"+e.label+"|"+e.text).encode()).hexdigest()
            if h not in seen and e.valid(): clean.append(e); seen.add(h)
        self.path.write_text(json.dumps([asdict(x) for x in clean],ensure_ascii=False,indent=2),encoding="utf-8")
        return clean
