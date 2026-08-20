from __future__ import annotations
import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

FORBIDDEN_PATTERNS = [
    "allow_origins=[\"*\"]",
    "password =",
    "api_key =",
]


def scan_python() -> dict:
    findings = []
    for p in ROOT.rglob('*.py'):
        if any(part in {'.venv','venv','__pycache__'} for part in p.parts):
            continue
        try:
            text = p.read_text(encoding='utf-8', errors='ignore')
            ast.parse(text)
        except SyntaxError as e:
            findings.append({"severity":"high","file":str(p.relative_to(ROOT)),"issue":f"SyntaxError: {e}"})
        for pattern in FORBIDDEN_PATTERNS:
            if pattern in text:
                findings.append({"severity":"review","file":str(p.relative_to(ROOT)),"issue":f"Patrón sensible: {pattern}"})
    return {"files_scanned": len(list(ROOT.rglob('*.py'))), "findings": findings}


def audit_env() -> list[dict]:
    findings=[]
    for p in ROOT.glob('.env*'):
        text=p.read_text(encoding='utf-8',errors='ignore')
        if 'API_KEY=' in text or 'PASSWORD=' in text or 'SECRET=' in text:
            findings.append({"severity":"review","file":p.name,"issue":"Archivo .env de ejemplo contiene variables sensibles; verificar que sean placeholders y no secretos reales."})
    return findings

if __name__ == '__main__':
    import json
    print(json.dumps({"python":scan_python(),"env":audit_env()},indent=2,ensure_ascii=False))
