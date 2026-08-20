"""Configuración centralizada de producción.

Las credenciales se leen exclusivamente de variables de entorno.
Nunca deben escribirse dentro del código.
"""
from __future__ import annotations

import os
from dataclasses import dataclass


def env_bool(name: str, default: bool = False) -> bool:
    value = os.getenv(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


@dataclass(frozen=True)
class Settings:
    app_env: str = os.getenv("GISAM_ENV", "development")
    host: str = os.getenv("GISAM_HOST", "0.0.0.0")
    port: int = int(os.getenv("GISAM_PORT", "8000"))
    api_key: str = os.getenv("GISAM_API_KEY", "")
    cors_origins: str = os.getenv("GISAM_CORS_ORIGINS", "*")
    database_url: str = os.getenv("GISAM_DATABASE_URL", "")
    jwt_secret: str = os.getenv("GISAM_JWT_SECRET", "")
    llm_provider: str = os.getenv("GISAM_LLM_PROVIDER", "local")
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    spotify_client_id: str = os.getenv("SPOTIFY_CLIENT_ID", "")
    spotify_client_secret: str = os.getenv("SPOTIFY_CLIENT_SECRET", "")
    spotify_redirect_uri: str = os.getenv("SPOTIFY_REDIRECT_URI", "")
    log_level: str = os.getenv("GISAM_LOG_LEVEL", "INFO")


settings = Settings()
