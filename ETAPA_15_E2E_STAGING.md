# GISAM Etapa 15 · Integración extremo a extremo en staging

## Objetivo
Comprobar el recorrido completo sin mezclar secretos ni datos de producción:

`Flutter → API → autenticación → Safety → DL/ML → memoria/RAG → LLM → respuesta → PostgreSQL`

## Qué se valida en código
- Contrato del orquestador con DL, ML, memoria, RAG, Safety, LLM y personalidad.
- Aislamiento del `user_id` en la recuperación de memoria.
- Selección del proveedor LLM cuando está disponible.
- Fallback y Safety Gate permanecen fuera del LLM.

## Smoke test externo
Configura únicamente la URL pública de staging:

```bash
GISAM_STAGING_URL=https://tu-staging.example python backend/integration_tests/stage15_external_smoke.py
```

No coloques API keys en este script.

## Checklist de integración real
- [ ] Flutter obtiene sesión válida.
- [ ] Google OAuth devuelve un ID token verificable en backend.
- [ ] API acepta únicamente el usuario autenticado.
- [ ] PostgreSQL staging responde.
- [ ] `/health` responde 200.
- [ ] Chat llega al orquestador.
- [ ] DL y ML devuelven inferencias.
- [ ] Memoria devuelve solo registros del usuario actual.
- [ ] RAG recupera fuentes autorizadas.
- [ ] LLM recibe contexto filtrado.
- [ ] Safety Gate puede detener/modificar el flujo antes del LLM.
- [ ] La respuesta vuelve a Flutter.
- [ ] Logs no contienen tokens, contraseñas ni contenido sensible innecesario.

## Criterio de salida
No se considera listo para producción hasta que todas las casillas anteriores estén verificadas con servicios reales y pruebas de carga/seguridad apropiadas.
