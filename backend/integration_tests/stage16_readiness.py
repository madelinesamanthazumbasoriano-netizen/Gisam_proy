"""Checks de configuración para staging. No realiza llamadas a proveedores ni imprime secretos."""
import os

REQUIRED = [
    "GISAM_ENV", "GISAM_DATABASE_URL", "GISAM_JWT_SECRET",
    "GOOGLE_CLIENT_ID", "GISAM_LLM_BASE_URL", "GISAM_LLM_API_KEY", "GISAM_LLM_MODEL"
]

def check():
    missing=[k for k in REQUIRED if not os.getenv(k)]
    if os.getenv("GISAM_ENV") != "staging":
        missing.append("GISAM_ENV=staging")
    return missing

if __name__ == "__main__":
    missing=check()
    if missing:
        print("STAGING_NOT_READY")
        for k in missing: print(k)
        raise SystemExit(1)
    print("STAGING_CONFIG_READY")
