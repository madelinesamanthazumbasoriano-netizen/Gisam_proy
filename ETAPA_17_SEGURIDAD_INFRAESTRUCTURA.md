# GISAM Etapa 17 - Seguridad de infraestructura

## Objetivo
Convertir las reglas de seguridad de GISAM en controles de despliegue verificables antes de producción.

## Arquitectura objetivo

```text
📱 Flutter
   │ HTTPS/WSS
   ▼
🛡️ Reverse proxy / gateway
   │
   ▼
🌐 FastAPI
   │
   ├── Auth / OAuth
   ├── Rate limit
   ├── Safety
   └── GISAM Core
          │
          ▼
      🗄️ PostgreSQL
```

PostgreSQL no debe quedar publicado directamente a Internet.

## Secretos
Nunca almacenar en el repositorio:
- API keys
- JWT secrets
- contraseñas de DB
- OAuth client secrets
- tokens de proveedores

Los `.env.example` contienen placeholders y no son secretos.

## TLS
En producción, TLS debe terminar en un reverse proxy/gateway y la aplicación debe aceptar tráfico seguro solamente. Para WebSocket se usa WSS.

## CORS
Solo se permiten orígenes explícitamente configurados. No usar `*` en producción cuando hay autenticación.

## Backups
Las copias de PostgreSQL deben cifrarse, tener retención definida y probar restauración periódicamente.

## Logs
No registrar contraseñas, tokens, Authorization headers, cookies de sesión ni conversaciones completas. Usar `request_id` para correlación.

## Estado
- Controles de código: implementados/preparados.
- Validación contra infraestructura real: pendiente.
- Prueba de TLS real: pendiente.
- Prueba de backup/restore real: pendiente.
- Revisión de secretos en CI: pendiente de conectar al pipeline.
