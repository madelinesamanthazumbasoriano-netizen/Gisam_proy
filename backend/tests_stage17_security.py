import os
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import tempfile
from pathlib import Path
import unittest

from security.stage17.infrastructure import load_security_config
from security.stage17.secret_scan import scan

class Stage17SecurityTests(unittest.TestCase):
    def test_production_requires_origins(self):
        old = dict(os.environ)
        try:
            os.environ["GISAM_ENV"] = "production"
            os.environ.pop("GISAM_ALLOWED_ORIGINS", None)
            with self.assertRaises(RuntimeError):
                load_security_config()
        finally:
            os.environ.clear(); os.environ.update(old)

    def test_production_config(self):
        old = dict(os.environ)
        try:
            os.environ["GISAM_ENV"] = "production"
            os.environ["GISAM_ALLOWED_ORIGINS"] = "https://app.example"
            cfg = load_security_config()
            self.assertTrue(cfg.require_https)
            self.assertTrue(cfg.require_auth)
        finally:
            os.environ.clear(); os.environ.update(old)

    def test_secret_scanner_does_not_flag_examples(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / ".env.example").write_text("API_KEY=CHANGE_ME_EXAMPLE_LONG_VALUE", encoding="utf-8")
            (root / "safe.py").write_text("API_KEY = '<runtime-secret>'\n", encoding="utf-8")
            self.assertEqual(scan(root), [])

if __name__ == "__main__":
    unittest.main()
