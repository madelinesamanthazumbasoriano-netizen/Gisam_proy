"""Autenticación mínima y extensible para la API.

En desarrollo puede desactivarse con GISAM_AUTH_REQUIRED=false.
En producción debe activarse y GISAM_JWT_SECRET debe existir.
"""
from __future__ import annotations

import hashlib
import hmac
import os
from fastapi import Header, HTTPException

AUTH_REQUIRED = os.getenv("GISAM_AUTH_REQUIRED", "false").lower() == "true"
API_KEY = os.getenv("GISAM_API_KEY", "")


def require_api_access(
    x_gisam_key: str | None = Header(default=None),
) -> None:
    if not AUTH_REQUIRED:
        return
    if not API_KEY:
        raise HTTPException(status_code=500, detail="Autenticación no configurada")
    if not x_gisam_key or not hmac.compare_digest(x_gisam_key, API_KEY):
        raise HTTPException(status_code=401, detail="No autorizado")


def hash_identifier(identifier: str) -> str:
    """Hash estable para logs y métricas, evitando exponer el identificador."""
    return hashlib.sha256(identifier.encode("utf-8")).hexdigest()[:16]
