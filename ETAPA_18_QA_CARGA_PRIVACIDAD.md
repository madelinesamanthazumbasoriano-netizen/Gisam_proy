# GISAM Etapa 18
## QA + pruebas de carga + privacidad final

Objetivo: validar que GISAM mantiene aislamiento, estabilidad y comportamiento predecible antes de la beta móvil.

### Criterios de aceptación
1. Un usuario no puede leer ni modificar recursos de otro usuario.
2. Los logs no deben exponer secretos ni tokens.
3. Errores controlados no deben devolver trazas internas al cliente.
4. El backend debe mantener salud bajo carga autorizada de staging.
5. PostgreSQL debe mantener conexiones dentro de límites configurados.
6. WebSocket y HTTP deben cerrar sesiones inválidas correctamente.
7. Los datos de entrenamiento requieren aprobación y anonimización.

### Métricas de staging
Registrar p50/p95/p99, tasa de errores, CPU, RAM, latencia de DB, conexiones DB y reinicios.

### Estado
Los checks locales incluidos son una validación inicial. La carga real y la integración con servicios externos quedan pendientes hasta disponer del staging real y sus credenciales.
