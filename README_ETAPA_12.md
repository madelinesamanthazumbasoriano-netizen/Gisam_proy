# GISAM · Etapa 12

## Auditoría y seguridad defensiva

La Etapa 12 congela el desarrollo funcional y concentra el trabajo en verificar la seguridad de lo construido.

### Resultado

- auditor estático básico
- prueba de sintaxis de todo el árbol Python
- checklist de autenticación/autorización
- checklist de OAuth
- checklist de API/WebSocket
- checklist de secretos
- checklist de PostgreSQL
- checklist de privacidad de memoria y conversaciones
- criterios de salida a producción

### Ejecutar auditoría

Desde `backend`:

```bash
python -m security.audit_stage12
```

### Ejecutar prueba

```bash
pytest tests/test_stage12_audit.py
```

> La auditoría estática no sustituye un pentest autorizado, revisión de infraestructura ni pruebas reales de producción.
