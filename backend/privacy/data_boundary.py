from __future__ import annotations
from dataclasses import dataclass
from typing import Any

@dataclass(frozen=True)
class UserScope:
    user_id: str

class PrivacyViolation(PermissionError):
    pass

def require_owner(scope: UserScope, resource_user_id: str) -> None:
    if not scope.user_id or scope.user_id != resource_user_id:
        raise PrivacyViolation("Recurso fuera del ámbito del usuario")

def sanitize_training_record(record: dict[str, Any]) -> dict[str, Any]:
    """Allow only explicitly approved, anonymized fields into training."""
    if not record.get("approved") or not record.get("anonymized"):
        raise ValueError("El registro debe estar aprobado y anonimizado")
    allowed = ("input_text", "label", "source", "metadata")
    return {k: record[k] for k in allowed if k in record}
