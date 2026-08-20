# GISAM Etapa 4

## Objetivo
Convertir el progreso de GISAM en estado persistente por usuario y conectar las primeras funciones sociales.

## Incluido
- Perfil persistente
- Árbol persistente
- XP y niveles
- Misiones persistentes
- Completar misiones
- Amigos persistentes
- Invitaciones QR firmadas y con expiración
- Servicios Flutter para consumir estos endpoints
- Pantallas de perfil, misiones y amigos

## QR
El QR/token es una invitación temporal firmada. No contiene contraseña ni secreto.
Para producción se debe mantener `GISAM_QR_SECRET` fuera del código.

## Siguiente
- PostgreSQL real
- migraciones Alembic
- refresh tokens / rotación
- WebSocket autenticado
- sincronización offline
- OAuth Spotify
- STT/TTS
- moderación
- almacenamiento seguro
- pruebas de integración
