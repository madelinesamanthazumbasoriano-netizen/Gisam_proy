import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from security.audit_stage12 import scan_python


def test_python_tree_parses():
    result = scan_python()
    syntax = [x for x in result['findings'] if x['issue'].startswith('SyntaxError')]
    assert not syntax, syntax
