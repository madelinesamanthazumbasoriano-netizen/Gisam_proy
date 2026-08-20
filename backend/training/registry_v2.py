from __future__ import annotations
import json
from pathlib import Path
from datetime import datetime, timezone

class ModelRegistry:
    def __init__(self,path):
        self.path=Path(path); self.path.parent.mkdir(parents=True,exist_ok=True)
        if not self.path.exists(): self.path.write_text("[]",encoding="utf-8")
    def list(self): return json.loads(self.path.read_text(encoding="utf-8"))
    def register(self,name,version,metrics,artifact,status="candidate"):
        rows=self.list(); rows.append({"name":name,"version":version,"metrics":metrics,"artifact":artifact,"status":status,"created_at":datetime.now(timezone.utc).isoformat()})
        self.path.write_text(json.dumps(rows,indent=2,ensure_ascii=False),encoding="utf-8")
    def promote(self,name,version):
        rows=self.list()
        for r in rows:
            if r["name"]==name: r["status"]="production" if r["version"]==version else ("archived" if r["status"]=="production" else r["status"])
        self.path.write_text(json.dumps(rows,indent=2,ensure_ascii=False),encoding="utf-8")
