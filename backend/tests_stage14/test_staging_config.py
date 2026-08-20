import os
from backend.staging.check_config import check

def test_staging_config_with_safe_values(monkeypatch):
    monkeypatch.setenv('GISAM_ENV', 'staging')
    monkeypatch.setenv('GISAM_JWT_SECRET', 'x' * 48)
    monkeypatch.setenv('GISAM_DATABASE_URL', 'postgresql+psycopg://user:pass@db:5432/gisam')
    monkeypatch.setenv('GOOGLE_CLIENT_ID', 'client-id')
    assert all(c.ok for c in check())
