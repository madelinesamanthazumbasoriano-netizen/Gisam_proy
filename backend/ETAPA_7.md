# GISAM Etapa 7: Cerebro central

Pipeline: entrada -> Safety Gate -> DL -> ML -> memoria -> RAG -> LLM/fallback -> personalidad -> respuesta.

Reglas:
- La memoria del usuario está separada del dataset de entrenamiento.
- No hay aprendizaje automático directo desde conversaciones.
- Solo material legalmente utilizable entra a conocimiento.
- El entrenamiento requiere aprobación + anonimización + validación.
- El LLM nunca recibe claves de proveedor desde Flutter.
- GISAM no diagnostica ni sustituye atención profesional.
