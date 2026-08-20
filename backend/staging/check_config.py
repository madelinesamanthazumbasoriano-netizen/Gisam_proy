from __future__ import annotations
import os
from dataclasses import dataclass

@dataclass
class Check:
    name: str
    ok: bool
    detail: str

def check() -> list[Check]:
    env = os.getenv('GISAM_ENV', 'development').lower()
    secret = os.getenv('GISAM_JWT_SECRET', '')
    db = os.getenv('GISAM_DATABASE_URL', '')
    google = os.getenv('GOOGLE_CLIENT_ID', '')
    checks = [
        Check('environment', env in {'staging', 'production'}, env),
        Check('jwt_secret', len(secret) >= 32 and secret not in {'change-me', 'dev-only-change-me'}, 'configured' if secret else 'missing'),
        Check('database', db.startswith(('postgresql://', 'postgresql+psycopg://')), 'postgresql configured' if db else 'missing'),
        Check('google_client_id', bool(google), 'configured' if google else 'not configured'),
    ]
    return checks

def main() -> int:
    checks = check()
    for c in checks:
        print(f"{'PASS' if c.ok else 'WARN'} {c.name}: {c.detail}")
    hard = [c for c in checks if c.name in {'environment','jwt_secret','database'} and not c.ok]
    return 1 if hard else 0

if __name__ == '__main__':
    raise SystemExit(main())
