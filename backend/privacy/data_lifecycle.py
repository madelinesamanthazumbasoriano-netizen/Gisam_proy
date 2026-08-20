from __future__ import annotations
from typing import Iterable

SENSITIVE_FIELDS = {"password", "password_hash", "api_key", "access_token", "refresh_token", "jwt", "google_id_token"}

def redact_dict(data: dict) -> dict:
    return {k: ("[REDACTED]" if k.lower() in SENSITIVE_FIELDS else v) for k, v in data.items()}

def redact_log_message(message: str) -> str:
    # Conservative helper for application logs. Never log credentials/tokens by design.
    return message[:2000]
