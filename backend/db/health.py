from sqlalchemy import text
from .database import engine

def database_health():
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return {"ok": True, "backend": engine.url.get_backend_name()}
    except Exception as exc:
        return {"ok": False, "error": type(exc).__name__}
