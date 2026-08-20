"""Smoke test opcional contra un backend de staging ya desplegado.
Uso: GISAM_STAGING_URL=https://... python stage15_external_smoke.py
"""
import os
import sys
import urllib.request
import json

base = os.getenv("GISAM_STAGING_URL")
if not base:
    print("SKIP: GISAM_STAGING_URL no configurada")
    raise SystemExit(0)

url = base.rstrip("/") + "/health"
try:
    with urllib.request.urlopen(url, timeout=10) as response:
        payload = json.loads(response.read().decode("utf-8"))
        assert response.status == 200
        assert payload.get("ok") is True
        print("PASS /health", payload)
except Exception as exc:
    print(f"FAIL /health: {exc}")
    raise SystemExit(1)
