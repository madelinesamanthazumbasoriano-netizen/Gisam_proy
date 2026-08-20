"""Stage 17 production-infrastructure security checks."""
from __future__ import annotations
import os
from dataclasses import dataclass

@dataclass(frozen=True)
class SecurityConfig:
    environment: str
    require_https: bool
    require_auth: bool
    allowed_origins: tuple[str, ...]
    max_body_bytes: int


def load_security_config() -> SecurityConfig:
    env = os.getenv("GISAM_ENV", "development").lower()
    origins = tuple(x.strip() for x in os.getenv("GISAM_ALLOWED_ORIGINS", "").split(",") if x.strip())
    max_body = int(os.getenv("GISAM_MAX_BODY_BYTES", "1048576"))
    if env == "production" and not origins:
        raise RuntimeError("GISAM_ALLOWED_ORIGINS must be configured in production")
    if max_body <= 0:
        raise RuntimeError("GISAM_MAX_BODY_BYTES must be positive")
    return SecurityConfig(
        environment=env,
        require_https=env == "production",
        require_auth=env != "development" or os.getenv("GISAM_AUTH_REQUIRED", "false").lower() == "true",
        allowed_origins=origins,
        max_body_bytes=max_body,
    )
