# Versiones de GISAM

| Inicio | Comportamiento |
| --- | --- |
| `python main_offline.py` | Nunca realiza solicitudes de red. Usa Vosk local si está instalado. |
| `python main_online.py` | Prefiere servicios conectados; si la red falla, pasa a local automáticamente. |
| `python main.py` | Modo automático: detecta la red en cada interacción y elige la ruta disponible. |

El modo conectado habilita la transcripción en línea y la sincronización de fuentes
aprobadas. El modo local conserva texto, memoria local, cámara local, respuestas y
entrenamiento, pero requiere un modelo Vosk local para transcribir voz sin Internet.

Cuando se actualizan fuentes educativas permitidas, GISAM reentrena localmente un
índice ML de temas. Este índice organiza conocimiento; no modifica el clasificador
psicológico ni sustituye una evaluación profesional.
