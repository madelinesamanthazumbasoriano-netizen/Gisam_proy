# Uso sin Internet

GISAM está configurado en modo local: no usa reconocimiento de Google ni descarga
modelos al ejecutarse. El texto y la síntesis de voz local funcionan sin modelos
adicionales; para mantener calidad en voz, rostro y memoria añade estos recursos
antes de iniciar la aplicación:

| Función | Ubicación local requerida |
| --- | --- |
| Transcripción española | `models/vosk-es/` (modelo Vosk descomprimido) |
| Emoción facial | `models/face_emotion.onnx` (ONNX FER de 7 clases: angry, disgust, fear, happy, sad, surprise, neutral) |
| Memoria semántica | `models/embeddings/` (modelo SentenceTransformer local) |
| Generación local | `models/generative/` (modelo Transformers ya descargado) |

Instala dependencias y copia los modelos mientras tengas conexión; después puedes
desconectar el equipo. Si falta un modelo, GISAM indica la ausencia y usa texto o
entrada manual en vez de enviar datos a Internet.
