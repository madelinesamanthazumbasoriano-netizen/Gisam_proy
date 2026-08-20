# GISAM Etapa 9 ampliada

Además de conocimiento, RAG y entrenamiento controlado, esta etapa incorpora una primera capa de seguridad de producción y autenticación con Google.

### Seguridad
- JWT con validación de secreto en producción.
- Cabeceras HTTP.
- separación de secretos backend/móvil.
- preparación para HTTPS/WSS.
- documentación de controles pendientes.

### Google Sign-In
Flutter obtiene un ID token; el backend lo verifica y emite el JWT propio de GISAM.

```text
Flutter
  ↓
Google Sign-In
  ↓
ID Token
  ↓ HTTPS
FastAPI /auth/google/token
  ↓
verificación Google
  ↓
cuenta GISAM
  ↓
JWT GISAM
```

### Importante
Google Sign-In no reemplaza la autorización de GISAM. El JWT emitido por GISAM sigue siendo el que protege los recursos internos.

La protección de producción requiere además CORS estricto, rate limiting, HTTPS/WSS, PostgreSQL, rotación de secretos, logging sin PII y pruebas de seguridad.
