# API móvil de GISAM

## Arranque

```bash
python -m pip install -r requirements.txt
python api.py
```

La API queda en:

`http://0.0.0.0:8000`

Prueba:

`GET /health`

## Chat

`POST /chat`

```json
{
  "user_id": "usuario_1",
  "message": "Hoy me siento bastante ansioso"
}
```

La respuesta incluye emoción estimada, ML, DL, respuesta final y si el LLM fue utilizado.

## Arquitectura

Flutter
→ FastAPI
→ pipeline híbrido
→ emoción multimodal
→ ML + DL
→ respuesta segura / LLM local opcional
→ personalidad
→ memoria SQLite
→ progreso/misiones

## LLM

El backend busca un modelo local en:

`models/generative/`

No descarga pesos automáticamente.

Si el modelo no existe, GISAM continúa funcionando con el motor híbrido y sus respuestas seguras.

## Importante

La detección emocional es orientativa. No diagnostica trastornos.

El LLM tampoco debe diagnosticar ni sustituir a profesionales. Las señales de crisis mantienen prioridad sobre la generación libre.
