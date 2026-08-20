# GISAM Etapa 12 · Auditoría y pruebas de seguridad

Esta etapa no agrega funcionalidades de producto. Su objetivo es revisar defensivamente lo construido en las etapas anteriores antes de exponer GISAM a usuarios reales.

## Alcance

- autenticación y autorización
- JWT y expiración
- Google OAuth
- aislamiento por usuario
- API REST
- WebSocket/WSS
- rate limiting
- CORS y cabeceras
- secretos y configuración
- PostgreSQL
- memoria y conversaciones
- RAG y conocimiento
- pipeline de entrenamiento
- Flutter
- manejo de errores y logs

## Pruebas automatizadas incluidas

`backend/tests/test_stage12_audit.py` comprueba que el árbol Python pueda analizarse sintácticamente. `backend/security/audit_stage12.py` ejecuta una revisión estática básica y marca patrones que requieren revisión manual.

## Pruebas manuales obligatorias antes de producción

1. Intentar acceder al perfil de otro usuario con el JWT del usuario actual. Debe responder 403.
2. Intentar usar un JWT expirado o alterado. Debe responder 401.
3. Intentar reutilizar un refresh token después de revocarlo, cuando la revocación esté habilitada.
4. Probar Google OAuth con issuer, audience, expiración y firma incorrectos. Debe rechazarse.
5. Enviar peticiones por encima del límite. Debe responder 429.
6. Enviar un cuerpo mayor al límite. Debe responder 413.
7. Verificar que una excepción no revele stack traces, rutas internas, secretos o SQL.
8. Verificar que las conversaciones y memorias solo sean accesibles por su propietario.
9. Verificar que las claves de LLM, Google y PostgreSQL nunca estén en Flutter ni en el repositorio.
10. Verificar HTTPS/WSS y HSTS en el entorno público.
11. Ejecutar pruebas de recuperación y restauración de PostgreSQL.
12. Revisar logs para confirmar que no registren contraseñas, tokens, contenido sensible innecesario ni ID tokens completos.

## Criterio de salida

GISAM no se considera listo para producción solo por pasar estas pruebas. Antes del lanzamiento debe existir una revisión independiente, infraestructura TLS correcta, gestión de secretos, copias de seguridad, monitorización y un plan de respuesta a incidentes.

## Regla de pruebas

Las pruebas de seguridad deben ejecutarse únicamente contra sistemas propios o entornos donde exista autorización explícita. No incluye explotación de terceros.
