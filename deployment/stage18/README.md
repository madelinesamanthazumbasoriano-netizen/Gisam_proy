# GISAM Etapa 18: QA, carga y privacidad final

Esta etapa congela funcionalidades y prueba comportamiento defensivo antes de beta.

## Alcance
- aislamiento entre usuarios
- redacción de secretos en logs
- pruebas ligeras de latencia local
- simulación de concurrencia
- preparación para pruebas de carga reales en staging

## Importante
Los tests incluidos son seguros y locales. No realizan ataques ni generan tráfico contra sistemas externos. Las pruebas de carga reales deben ejecutarse únicamente sobre infraestructura propia de staging, con límites definidos.

## Ejecutar
Desde `backend/`:

```bash
python tests_stage18/run_stage18.py
```

Para una prueba de carga real, usar una herramienta autorizada (por ejemplo, k6/Locust) contra el endpoint de staging y registrar p50/p95/p99, errores, CPU, RAM y conexiones de DB.
