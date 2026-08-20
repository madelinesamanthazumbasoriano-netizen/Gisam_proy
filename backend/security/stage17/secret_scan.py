"""Small local secret/config hygiene scanner. It never prints secret values."""
from __future__ import annotations
import re
from pathlib import Path

PATTERNS = [
    re.compile(r"(?i)(api[_-]?key|secret|password|token)\s*=\s*['\"]?(?!<|CHANGE_ME|your_|example|placeholder|null|None)[A-Za-z0-9_./+\-=]{16,}"),
]
IGNORED_NAMES = {".env.example", ".env.staging.example", ".env.stage11.example", ".env.stage8.example", ".env.stage7.example"}


def scan(root: str | Path) -> list[str]:
    root = Path(root)
    findings: list[str] = []
    for p in root.rglob("*"):
        if not p.is_file() or p.name in IGNORED_NAMES or ".git" in p.parts:
            continue
        try:
            text = p.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for i, line in enumerate(text.splitlines(), 1):
            if any(pattern.search(line) for pattern in PATTERNS):
                findings.append(f"{p.relative_to(root)}:{i}: possible hard-coded secret")
    return findings
