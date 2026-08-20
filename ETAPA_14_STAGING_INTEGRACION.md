# GISAM Etapa 14 · Staging e integración real

## Objetivo
Preparar un entorno de *staging* separado de producción para conectar PostgreSQL, Google OAuth y proveedores externos sin exponer secretos ni tocar datos reales.

## Incluido
- perfil `.env.staging.example`
- PostgreSQL 16 para staging mediante Docker Compose
- healthcheck de PostgreSQL
- validador de configuración de staging
- prueba automatizada de configuración segura
- checklist de despliegue y rollback

## Flujo
Flutter → API staging → PostgreSQL staging / proveedores de prueba

Producción permanece separada. Nunca usar la base de staging para datos reales ni viceversa.

## Reglas
1. Las claves reales no se guardan en Git ni en el APK.
2. Usar un secreto JWT diferente al de producción.
3. Usar OAuth client IDs separados cuando el proveedor lo permita.
4. Migraciones con Alembic antes de probar la aplicación.
5. Crear datos de prueba sintéticos, no conversaciones reales.
6. Registrar un plan de rollback antes de cada migración.

## Comprobaciones
Ejecutar desde `backend` con el paquete del proyecto en `PYTHONPATH`:

```bash
python -m staging.check_config
pytest -q tests_stage14
```

La configuración del validador no demuestra que un servicio externo esté operativo. Para eso hace falta ejecutar el staging real con sus credenciales y endpoints.
