# Staging services

Use a separate database/project/account from production. Do not commit the real `.env` file.

Recommended secret names: `GISAM_JWT_SECRET`, `GISAM_LLM_API_KEY`, `GISAM_DATABASE_URL`.

Before enabling external services, verify billing, quotas, allowed origins, Google OAuth client configuration, and data retention policies.
