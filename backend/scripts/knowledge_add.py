import argparse
from pathlib import Path
from knowledge.ingest import KnowledgeIngestor
from knowledge.schema import KnowledgeItem

p=argparse.ArgumentParser(); p.add_argument("--title",required=True); p.add_argument("--text",required=True); p.add_argument("--source-url",default=""); p.add_argument("--author",default=""); p.add_argument("--license",default=""); p.add_argument("--topic",default="general"); p.add_argument("--approve",action="store_true")
a=p.parse_args()
i=KnowledgeItem("manual",a.title,a.author,a.license,a.source_url,a.topic,a.text,a.approve)
KnowledgeIngestor(Path("knowledge/knowledge_items.json")).add(i)
print("guardado; aprobado:",i.approved)
