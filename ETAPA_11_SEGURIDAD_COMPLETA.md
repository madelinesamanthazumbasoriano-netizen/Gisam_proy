# GISAM Etapa 11 · Seguridad completa

Esta etapa se centra exclusivamente en endurecer el sistema. No añade funcionalidades de producto.

## Controles implementados
- Validación del secreto JWT en producción.
- Producción exige `GISAM_AUTH_REQUIRED=true`.
- CORS configurable y sin comodín en producción.
- Rate limiting por IP a nivel de aplicación.
- Límite de tamaño de payload.
- `X-Request-ID` para trazabilidad sin exponer identidad.
- Cabeceras de seguridad: nosniff, frame denial, referrer policy y permissions policy.
- HSTS y CSP mínima en producción.
- Verificación de identidad: el `user_id` de la petición debe coincidir con el `sub` del JWT.
- No se almacenan contraseñas de Google.
- API keys y secretos permanecen en backend.
- Errores internos no se devuelven con trazas al cliente.

## Reglas de producción
Configurar:

```env
GISAM_ENV=production
GISAM_AUTH_REQUIRED=true
GISAM_JWT_SECRET=<secreto aleatorio de al menos 32 caracteres>
GISAM_ALLOWED_ORIGINS=https://tu-dominio-o-origen-autorizado
GISAM_MAX_BODY_BYTES=1048576
GISAM_RATE_LIMIT=60
GISAM_RATE_WINDOW_SECONDS=60
```

HTTPS/WSS se habilita en la capa de despliegue/reverse proxy. El backend no debe publicarse directamente a Internet sin TLS.

## Pruebas recomendadas
1. Intentar acceder a datos de otro `user_id` con un JWT diferente: debe devolver 403.
2. Superar el límite de solicitudes: debe devolver 429.
3. Enviar payload mayor al máximo: debe devolver 413.
4. Arrancar producción sin JWT secret: debe fallar de forma segura.
5. Arrancar producción con CORS `*`: debe fallar.
6. Comprobar que respuestas no incluyen stack traces.
7. Revisar que ningún secreto esté dentro del proyecto Flutter.

## Límite conocido
El rate limiter incluido es local al proceso. Para varias réplicas se deberá migrar a Redis o a un gateway/WAF compartido antes de escalar horizontalmente.
