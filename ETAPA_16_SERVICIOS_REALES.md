# GISAM Etapa 16 - Servicios reales en staging

Objetivo: conectar PostgreSQL, Google OAuth, LLM y voz en un entorno de staging sin exponer secretos en Flutter ni producción.

## Flujo
Flutter -> HTTPS/WSS -> FastAPI -> servicios GISAM -> PostgreSQL/LLM/Google

## Variables requeridas
- GISAM_ENV=staging
- GISAM_DATABASE_URL
- GISAM_JWT_SECRET
- GOOGLE_CLIENT_ID
- GISAM_LLM_BASE_URL
- GISAM_LLM_API_KEY
- GISAM_LLM_MODEL

Las credenciales reales deben existir solo en el gestor de secretos/entorno del servidor.

## Orden de conexión
1. PostgreSQL staging + migraciones.
2. Google OAuth y callback/ID token verification.
3. LLM adapter.
4. STT/TTS.
5. Flutter apuntando al endpoint de staging.
6. Smoke/E2E tests.

## Criterio de salida
No pasar a producción hasta que health, auth, aislamiento de usuarios, chat, memoria, RAG y servicios externos pasen en staging.
