# Aprendizaje autónomo seguro de GISAM

GISAM dispone de un ciclo de aprendizaje periódico que funciona en segundo plano.

## Qué hace automáticamente

1. Comprueba si el modo de operación permite Internet.
2. Consulta únicamente las URLs declaradas en `config.WEB_SOURCES`.
3. Comprueba redirecciones y conserva una huella SHA-256 del contenido.
4. Guarda el material educativo en SQLite.
5. Aprueba automáticamente únicamente las fuentes que pertenecen a la lista de permitidos.
6. Reentrena el índice temático local con ese material.
7. Reentrena los modelos ML y DL cuando cambia el dataset local validado y existen suficientes ejemplos.
8. Guarda el estado del último ciclo para evitar entrenamientos repetidos sin cambios.

## Qué NO hace

- No busca cualquier página de Internet.
- No convierte texto web en diagnósticos.
- No convierte texto web en etiquetas de respuesta emocional.
- No modifica las reglas de crisis.
- No aprende automáticamente tratamientos ni recomendaciones clínicas.
- No utiliza conversaciones como etiquetas de entrenamiento sin una validación previa.

El conocimiento web se utiliza como **material educativo y clasificación temática**. El entrenamiento de los modelos conversacionales utiliza el dataset local validado de GISAM.

## Periodicidad

Por defecto el ciclo se ejecuta cada 6 horas (`AUTO_LEARNING_INTERVAL_SECONDS = 21600`). Se puede cambiar desde `config.py`.

## Fuentes

Las fuentes se encuentran en `WEB_SOURCES`. Para ampliar el conocimiento psicológico de GISAM se agregan dominios y URLs concretos a esa lista, en lugar de permitir una navegación arbitraria.
