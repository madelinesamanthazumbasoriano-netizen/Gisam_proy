# GISAM Etapa 8 - Cerebro conversacional y voz

## Integrado
- Adaptador LLM compatible con APIs `/v1/chat/completions`.
- La API key queda exclusivamente en el backend.
- Fallback cuando no hay LLM configurado.
- STT local con Vosk para WAV PCM mono 16-bit.
- TTS local con pyttsx3.
- Pipeline voz -> texto -> cerebro -> respuesta -> audio.
- Endpoint protegido para transcripción + conversación.
- El orquestador conserva Safety Gate, ML/DL, memoria, RAG y personalidad.

## Configuración
En `.env` del backend:
`GISAM_LLM_BASE_URL`, `GISAM_LLM_API_KEY`, `GISAM_LLM_MODEL`, `GISAM_VOSK_MODEL`.

No colocar claves en Flutter.

## Estado
Esta etapa deja los adaptadores listos, pero no activa un proveedor externo hasta que se configure su API. Vosk requiere descargar legalmente un modelo de idioma y pyttsx3 usa el motor TTS disponible en el servidor.

## Próximo paso
Integración Flutter de chat/voz, persistencia de conversaciones autorizadas, almacenamiento de audio y pruebas de carga/seguridad.
