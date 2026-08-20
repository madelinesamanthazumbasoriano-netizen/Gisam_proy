"""Controles de seguridad de GISAM Etapa 11.
No sustituye un WAF/IDS gestionado, pero endurece la API desde la aplicación.
"""
from __future__ import annotations
import os, secrets, time, uuid
from collections import defaultdict, deque
from typing import Callable
import jwt
from fastapi import HTTPException, Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse

ENV = os.getenv("GISAM_ENV", "development").lower()
SECRET = os.getenv("GISAM_JWT_SECRET", "")
MAX_BODY = int(os.getenv("GISAM_MAX_BODY_BYTES", "1048576"))
RATE_LIMIT = int(os.getenv("GISAM_RATE_LIMIT", "60"))
RATE_WINDOW = int(os.getenv("GISAM_RATE_WINDOW_SECONDS", "60"))

PUBLIC_PATHS = {"/health", "/health/db", "/docs", "/openapi.json", "/redoc"}


def validate_runtime_security() -> None:
    if ENV == "production":
        if len(SECRET) < 32 or SECRET in {"DEV_ONLY_CHANGE_ME", "change-me", ""}:
            raise RuntimeError("GISAM_JWT_SECRET inseguro o ausente en producción")
        if os.getenv("GISAM_AUTH_REQUIRED", "false").lower() != "true":
            raise RuntimeError("GISAM_AUTH_REQUIRED=true es obligatorio en producción")
        if os.getenv("GISAM_ALLOWED_ORIGINS", "").strip() in {"", "*"}:
            raise RuntimeError("GISAM_ALLOWED_ORIGINS debe ser explícito en producción")


def bearer_subject(authorization: str | None) -> str | None:
    if not authorization or not authorization.lower().startswith("bearer "):
        return None
    token = authorization.split(" ", 1)[1].strip()
    try:
        payload = jwt.decode(token, SECRET, algorithms=["HS256"])
        return str(payload.get("sub")) if payload.get("sub") else None
    except Exception:
        return None


def authorize_subject(user_id: str, authorization: str | None) -> None:
    required = os.getenv("GISAM_AUTH_REQUIRED", "false").lower() == "true"
    if not required and ENV != "production":
        return
    subject = bearer_subject(authorization)
    if not subject or not secrets.compare_digest(subject, user_id):
        raise HTTPException(status_code=403, detail="Identidad no autorizada")


class SecurityMiddleware(BaseHTTPMiddleware):
    def __init__(self, app):
        super().__init__(app)
        self.hits: dict[str, deque[float]] = defaultdict(deque)

    async def dispatch(self, request: Request, call_next: Callable):
        rid = request.headers.get("X-Request-ID") or str(uuid.uuid4())
        request.state.request_id = rid
        if request.method in {"POST", "PUT", "PATCH"}:
            length = request.headers.get("content-length")
            if length and int(length) > MAX_BODY:
                return JSONResponse({"detail": "Payload demasiado grande"}, status_code=413)

        key = request.client.host if request.client else "unknown"
        now = time.monotonic()
        q = self.hits[key]
        while q and now - q[0] > RATE_WINDOW:
            q.popleft()
        if request.url.path not in PUBLIC_PATHS and len(q) >= RATE_LIMIT:
            return JSONResponse({"detail": "Demasiadas solicitudes"}, status_code=429,
                                headers={"Retry-After": str(RATE_WINDOW)})
        q.append(now)
        try:
            response = await call_next(request)
        except Exception:
            response = JSONResponse({"detail": "Error interno"}, status_code=500)
        response.headers["X-Request-ID"] = rid
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "no-referrer"
        response.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=()"
        if ENV == "production":
            response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
            response.headers["Content-Security-Policy"] = "default-src 'none'; frame-ancestors 'none'"
        return response
