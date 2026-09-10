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

El motor de lenguaje configurado para la API móvil es
`nvidia/nemotron-3.5-lightning-30b-a3b` mediante NVIDIA NIM. Antes de iniciar
`api.py`, crea `backend/.env` a partir de `.env.example` y asigna
`NVIDIA_API_KEY`. La clave se conserva en el backend y no debe añadirse a la
aplicación Flutter ni subirse al repositorio.

## Automatización de IA

Al arrancar la API, el ciclo de aprendizaje autorizado se ejecuta en segundo
plano como máximo una vez. Solo usa fuentes permitidas y ejemplos locales
validados; no usa conversaciones para entrenamiento. El estado no sensible se
consulta en `GET /health` bajo `automation`.

El backend busca un modelo local en:

`models/generative/`

No descarga pesos automáticamente.

Si el modelo no existe, GISAM continúa funcionando con el motor híbrido y sus respuestas seguras.

## Importante

La detección emocional es orientativa. No diagnostica trastornos.

El LLM tampoco debe diagnosticar ni sustituir a profesionales. Las señales de crisis mantienen prioridad sobre la generación libre.
