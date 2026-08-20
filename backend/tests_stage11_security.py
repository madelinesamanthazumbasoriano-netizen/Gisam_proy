import os
os.environ.setdefault('GISAM_ENV','development')
os.environ.setdefault('GISAM_AUTH_REQUIRED','false')
os.environ.setdefault('GISAM_JWT_SECRET','dev-test-secret-12345678901234567890')
from security_stage11 import bearer_subject
import jwt

def test_valid_subject():
    token=jwt.encode({'sub':'u1'}, os.environ['GISAM_JWT_SECRET'], algorithm='HS256')
    assert bearer_subject('Bearer '+token)=='u1'

def test_invalid_subject():
    assert bearer_subject('Bearer not-a-token') is None
