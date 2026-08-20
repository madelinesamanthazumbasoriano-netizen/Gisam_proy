from privacy.data_boundary import UserScope, PrivacyViolation, require_owner, sanitize_training_record
from privacy.data_lifecycle import redact_dict


def test_user_cannot_cross_boundary():
    require_owner(UserScope("A"), "A")
    try:
        require_owner(UserScope("A"), "B")
        assert False, "cross-user access must fail"
    except PrivacyViolation:
        pass


def test_training_requires_approval_and_anonymization():
    try:
        sanitize_training_record({"input_text": "x", "approved": True, "anonymized": False})
        assert False
    except ValueError:
        pass
    out = sanitize_training_record({"input_text": "x", "label": "neutral", "approved": True, "anonymized": True})
    assert out["input_text"] == "x"


def test_sensitive_values_are_redacted():
    out = redact_dict({"access_token": "secret", "name": "GISAM"})
    assert out["access_token"] == "[REDACTED]"
    assert out["name"] == "GISAM"
