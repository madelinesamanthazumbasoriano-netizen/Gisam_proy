# GISAM Etapa 9.5: Seguridad + Google Sign-In

## Seguridad
- JWT secret obligatorio y fuerte en producción.
- Cabeceras HTTP de seguridad.
- No se guardan contraseñas de Google.
- El backend verifica el ID token de Google usando firma, issuer, expiración y audience.
- El móvil solo envía el ID token al backend por HTTPS en producción.
- API keys y secretos permanecen en backend.
- `GISAM_ENV=production` bloquea el arranque con secretos inseguros.

## Google
Flujo:
1. Flutter abre Google Sign-In.
2. Google devuelve un ID token.
3. Flutter envía el ID token a `/auth/google/token`.
4. Backend verifica el token contra `GISAM_GOOGLE_CLIENT_ID`.
5. GISAM crea o recupera la cuenta local.
6. GISAM emite su propio JWT.

No se debe aceptar un `email` enviado por el cliente como prueba de identidad.

## Producción
- Usar HTTPS/WSS.
- Configurar un dominio/origen permitido para CORS.
- Activar rate limiting/WAF en el despliegue.
- Usar PostgreSQL online para persistencia.
- Rotar secretos si se filtran.
- Añadir recuperación de cuenta, revocación de sesiones y auditoría antes de un lanzamiento público.
