"""Controles de seguridad para GISAM. No sustituye un WAF ni una revisión profesional."""
from __future__ import annotations
import os, secrets
from fastapi import Request
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware

PRODUCTION = os.getenv("GISAM_ENV", "development").lower() == "production"

def validate_security_config():
    secret = os.getenv("GISAM_JWT_SECRET", "")
    if PRODUCTION and (len(secret) < 32 or secret == "DEV_ONLY_CHANGE_ME"):
        raise RuntimeError("GISAM_JWT_SECRET debe ser un secreto fuerte de >=32 caracteres en producción")
    if PRODUCTION and not os.getenv("GISAM_GOOGLE_CLIENT_ID"):
        raise RuntimeError("GISAM_GOOGLE_CLIENT_ID es obligatorio en producción")

class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        response = await call_next(request)
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "no-referrer"
        response.headers["Permissions-Policy"] = "camera=(), microphone=(self)"
        if PRODUCTION:
            response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
        return response

def generate_state() -> str:
    return secrets.token_urlsafe(32)
