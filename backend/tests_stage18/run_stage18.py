"""Lightweight Stage 18 QA runner. No network or production systems are touched."""
import runpy
from pathlib import Path

p = Path(__file__).with_name('test_stage18_qa.py')
ns = runpy.run_path(str(p))
checks = [v for k,v in ns.items() if k.startswith('test_')]
for fn in checks:
    fn()
print(f'STAGE18 QA: {len(checks)} checks passed')
