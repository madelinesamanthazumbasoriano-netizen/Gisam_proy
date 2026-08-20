from pathlib import Path

def ingest_text_file(path: str, source: str, license_name: str):
    """Solo procesa material que el proyecto tenga derecho a utilizar."""
    p = Path(path)
    return {"source":source,"license":license_name,"content":p.read_text(encoding="utf-8"),"approved":False}
