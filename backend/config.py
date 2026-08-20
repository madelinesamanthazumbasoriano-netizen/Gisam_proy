from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "database.db"
# offline: nunca permite red; online: la prefiere; auto: la usa solo si responde.
MODO_OPERACION = "auto"
HOST_COMPROBACION_RED = "1.1.1.1"
PUERTO_COMPROBACION_RED = 53
MODELS_DIR = BASE_DIR / "models"
VOSK_MODEL_PATH = MODELS_DIR / "vosk-es"
FACE_EMOTION_MODEL_PATH = MODELS_DIR / "face_emotion.onnx"
EMBEDDING_MODEL_PATH = MODELS_DIR / "embeddings"
GENERATIVE_MODEL_PATH = MODELS_DIR / "generative"
INPUT_SIZE = 128
HIDDEN_SIZE = 64
OUTPUT_SIZE = 4
LR = 0.001

# Aprendizaje web: solo fuentes educativas permitidas y trazables. El contenido
# se usa para el índice educativo; no genera diagnósticos ni reglas de crisis.
WEB_LEARNING_ENABLED = True
WEB_REFRESH_DAYS = 7
WEB_AUTO_TRAIN_INDEX = False
WEB_AUTO_APPROVE_ALLOWLIST = True
WEB_MIN_INDEX_FRAGMENTS = 3

# Aprendizaje autónomo: solo fuentes permitidas y dataset local validado.
AUTO_LEARNING_ENABLED = True
AUTO_LEARNING_INTERVAL_SECONDS = 21600  # 6 horas
AUTO_TRAIN_LOCAL_MODELS = True
AUTO_TRAIN_MIN_EXAMPLES = 12
AUTO_TRAIN_DL_EPOCHS = 40
WEB_SOURCES = (
    ("OMS - trastornos mentales", "https://www.who.int/es/news-room/fact-sheets/detail/mental-disorders"),
    ("NIMH - cuidado de salud mental", "https://www.nimh.nih.gov/health/topics/espanol/el-cuidado-de-su-salud-mental/el-cuidado-de-su-salud-mental"),
    ("APA - expresión emocional", "https://dictionary.apa.org/emotional-expression"),
)
