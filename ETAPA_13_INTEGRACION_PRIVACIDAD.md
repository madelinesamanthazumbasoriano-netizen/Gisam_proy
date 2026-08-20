# GISAM Etapa 13 · Integración + Privacidad

## Objetivo
Unir las piezas existentes y comprobar que el sistema respeta el aislamiento entre usuarios y el ciclo de vida de datos.

## Controles incorporados
- límite de ámbito por usuario (`UserScope`)
- rechazo explícito de acceso cruzado
- entrada de entrenamiento únicamente aprobada y anonimizada
- redacción de secretos en estructuras de logs
- política de retención y eliminación documentada
- pruebas automatizadas de contratos de privacidad

## Pruebas de integración recomendadas
- Usuario A no puede leer mensajes/memorias de B.
- Usuario B no puede completar/modificar misiones de A.
- Un token expirado no permite acceso.
- Un ID de Google de A no puede vincularse silenciosamente a B.
- Un registro no anonimizado no entra al dataset.
- Los logs no contienen tokens ni contraseñas.
- Exportación y eliminación afectan únicamente al usuario autenticado.

## No se considera producción todavía
Las pruebas con PostgreSQL remoto, Google OAuth real, TLS, proveedor LLM real y dispositivos móviles reales deben ejecutarse cuando estén disponibles las credenciales y servicios de staging.
