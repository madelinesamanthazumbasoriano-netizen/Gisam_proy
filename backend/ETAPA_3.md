# GISAM Etapa 3: identidad + tiempo real + persistencia

## Integrado
- Registro de usuarios.
- Contraseñas con hash Argon2 mediante `pwdlib`.
- OAuth2 Password + Bearer JWT para sesión del backend.
- Expiración configurable del access token.
- `/auth/register`, `/auth/token`, `/auth/me`.
- WebSocket `/ws/chat` para chat bidireccional.
- Capa que detecta SQLite/PostgreSQL mediante `GISAM_DATABASE_URL`.
- Cliente Flutter `RealtimeService` con `web_socket_channel`.

## Seguridad
- No guardar contraseñas en texto plano.
- No colocar JWT secret ni API keys en Flutter.
- En producción cambiar `GISAM_JWT_SECRET` por un secreto aleatorio fuerte.
- Usar HTTPS/WSS al publicar GISAM.
- Mantener SQLite para desarrollo; PostgreSQL es el objetivo para multiusuario.

FastAPI documenta OAuth2/Bearer/JWT y hashing como un patrón estándar para APIs. Flutter documenta HTTP y WebSockets como mecanismos de comunicación de aplicaciones móviles.

## Arranque
```bash
cd backend
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
set GISAM_JWT_SECRET=CAMBIA_ESTO
python api_produccion.py
```

Linux/macOS:
```bash
export GISAM_JWT_SECRET="$(openssl rand -hex 32)"
python api_produccion.py
```
