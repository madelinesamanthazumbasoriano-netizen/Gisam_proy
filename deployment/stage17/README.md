# GISAM Etapa 17 - Seguridad de infraestructura

Esta etapa endurece el despliegue y no agrega funcionalidades de usuario.

## Controles
- HTTPS obligatorio en producción a nivel de configuración.
- CORS mediante lista explícita de orígenes.
- Autenticación obligatoria fuera de desarrollo.
- Límite de tamaño de request configurable.
- Higiene de secretos y escaneo local sin imprimir valores.
- Separación de staging y producción.
- Recomendación de TLS terminado en reverse proxy/gateway.
- PostgreSQL sin exposición pública directa en producción.
- Logs sin tokens, contraseñas ni contenido de conversaciones.
- Backups cifrados y restauración probada.

## Importante
Este paquete no declara que un servidor real ya esté endurecido. Los controles deben validarse después de desplegar el staging real.
