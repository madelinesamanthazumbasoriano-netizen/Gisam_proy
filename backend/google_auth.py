"""Inicio de sesión con Google mediante Google ID Token.

El cliente móvil obtiene el ID token con Google Sign-In y lo envía por HTTPS.
El backend verifica firma, issuer, expiración y audiencia. Nunca confía en un email
recibido como texto plano.
"""
from __future__ import annotations
import os, sqlite3, uuid
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from google.oauth2 import id_token
from google.auth.transport import requests as google_requests
from auth_jwt import create_access_token, db

GOOGLE_CLIENT_ID = os.getenv("GISAM_GOOGLE_CLIENT_ID", "")
router = APIRouter(prefix="/auth/google", tags=["auth-google"])

class GoogleTokenRequest(BaseModel):
    id_token: str = Field(min_length=20, max_length=8192)

def init_google_auth():
    with db() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS cuentas_google (
            google_sub TEXT PRIMARY KEY,
            user_id TEXT NOT NULL UNIQUE,
            email TEXT,
            nombre TEXT,
            creado_en TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            ultimo_login TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )""")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_cuentas_google_email ON cuentas_google(email)")

def verify_google_token(raw_token: str):
    if not GOOGLE_CLIENT_ID:
        raise HTTPException(503, "Inicio de sesión con Google no configurado")
    try:
        info = id_token.verify_oauth2_token(raw_token, google_requests.Request(), GOOGLE_CLIENT_ID)
    except Exception as exc:
        raise HTTPException(401, "ID token de Google inválido") from exc
    if info.get("iss") not in {"accounts.google.com", "https://accounts.google.com"}:
        raise HTTPException(401, "Emisor de token no válido")
    if not info.get("sub"):
        raise HTTPException(401, "Token sin identificador de Google")
    return info

@router.post("/token")
def google_login(req: GoogleTokenRequest):
    info = verify_google_token(req.id_token)
    sub, email, name = str(info["sub"]), info.get("email"), info.get("name") or "Usuario GISAM"
    with db() as conn:
        row = conn.execute("SELECT user_id FROM cuentas_google WHERE google_sub=?", (sub,)).fetchone()
        if row:
            user_id = row[0]
            conn.execute("UPDATE cuentas_google SET email=?, nombre=?, ultimo_login=CURRENT_TIMESTAMP WHERE google_sub=?",
                         (email, name, sub))
        else:
            user_id = str(uuid.uuid4())
            # username estable y no derivado de datos sensibles.
            username = f"google_{sub[:20]}"
            conn.execute("INSERT INTO usuarios(id,username,password_hash) VALUES (?,?,?)",
                         (user_id, username, "!GOOGLE_OAUTH_ACCOUNT!"))
            conn.execute("""INSERT INTO cuentas_google(google_sub,user_id,email,nombre)
                            VALUES (?,?,?,?)""", (sub,user_id,email,name))
    return {
        "access_token": create_access_token(user_id, f"google_{sub[:20]}"),
        "token_type": "bearer",
        "user": {"id": user_id, "email": email, "name": name},
    }
