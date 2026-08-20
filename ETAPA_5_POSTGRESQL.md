# GISAM Etapa 5: PostgreSQL + Alembic

## Objetivo
Separar la persistencia de producción de SQLite y dejar el backend listo para una base de datos online.

## Incluido
- SQLAlchemy 2
- PostgreSQL/psycopg
- Alembic
- esquema inicial versionado
- Docker Compose para PostgreSQL local
- fallback SQLite para desarrollo
- script de migración del estado legacy
- configuración por `GISAM_DATABASE_URL`

## Base de datos online
Cuando tengas tu PostgreSQL online, no hace falta reescribir GISAM.
Solo configura:

```env
GISAM_DATABASE_URL=postgresql+psycopg://USUARIO:CONTRASEÑA@HOST:5432/BASE
```

y ejecuta:

```bash
alembic upgrade head
```

Después podremos migrar el estado existente con:

```bash
python scripts/migrate_legacy_state.py
```

No migra automáticamente conversaciones ni datasets de entrenamiento. Eso debe pasar por un pipeline separado.

## Importante
No subas `.env`.
No publiques contraseñas de PostgreSQL.
No pongas la URL privada de PostgreSQL en Flutter.

## Próxima etapa
- conectar el JWT con la tabla `users`
- refresh tokens y rotación
- WebSocket autenticado
- repositorios SQLAlchemy para todos los módulos
- transacciones y control de concurrencia
- almacenamiento de memoria por usuario
- sincronización offline
- OAuth externo
