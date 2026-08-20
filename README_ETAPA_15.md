# GISAM · Etapa 15

**Integración extremo a extremo y staging.**

Esta etapa no introduce secretos reales. Usa dobles de prueba para validar el cableado interno y un smoke test opcional para un servidor de staging.

## Pruebas locales
Desde `backend/`:

```bash
pytest integration_tests/stage15_e2e.py -q
```

Si el entorno no tiene todas las dependencias del proyecto, instala `requirements.txt` dentro del entorno virtual antes de ejecutar la suite.

## Siguiente paso
Una vez configuradas las APIs reales y la PostgreSQL online, ejecutar el checklist de `ETAPA_15_E2E_STAGING.md`.
