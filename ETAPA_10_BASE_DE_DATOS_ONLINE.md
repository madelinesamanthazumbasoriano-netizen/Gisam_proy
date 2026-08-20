# GISAM Etapa 10 - Base de datos online

## Objetivo
Consolidar la persistencia de GISAM en PostgreSQL y preparar la migración desde el almacenamiento SQLite usado por módulos legacy.

## Incluido
- PostgreSQL como persistencia de producción.
- Alembic `0002_platform_data`.
- Identidades OAuth (incluido Google) separadas de usuarios.
- Sesiones de refresh token persistidas por hash.
- Historial de chat por usuario.
- Memorias con consentimiento explícito.
- Documentos y chunks de conocimiento para RAG.
- Dataset de entrenamiento separado de conversaciones.
- Repositorios SQLAlchemy para chat, memoria, conocimiento y entrenamiento.
- Health check de base de datos.

## Arranque local
Desde `backend/`:

```bash
docker compose -f ../docker-compose.postgres.yml up -d
alembic upgrade head
```

Configura `GISAM_DATABASE_URL` antes de iniciar el backend.

## Base online
Cuando tengas el proveedor PostgreSQL:

```env
GISAM_DATABASE_URL=postgresql+psycopg://USUARIO:CONTRASEÑA@HOST:5432/BASE
```

Luego:

```bash
alembic upgrade head
```

No se requiere cambiar Flutter: Flutter solo habla con la API.

## Migración
No se mezclan automáticamente:
- conversaciones legacy
- memorias antiguas
- datasets de entrenamiento
- conocimiento no revisado

La migración debe ejecutarse con scripts específicos para evitar contaminar el dataset y preservar consentimiento.

## Diseño de datos
```text
users
 ├── oauth_identities
 ├── refresh_sessions
 ├── tree_state
 ├── missions
 ├── friendships
 ├── chat_messages
 └── user_memories

knowledge_documents
 └── knowledge_chunks

training_samples
```

Los embeddings están representados inicialmente como texto para mantener compatibilidad con PostgreSQL sin exigir una extensión vectorial. En una etapa posterior se puede activar pgvector y migrarlos a un tipo vectorial real.

## Próxima etapa
La Etapa 11 estará dedicada **enteramente a seguridad**: sesiones y rotación, rate limiting, CORS estricto, CSRF donde aplique, validación OAuth, gestión de secretos, auditoría, aislamiento de datos, protección de WebSocket, hardening de PostgreSQL, pruebas de seguridad y controles de privacidad.
