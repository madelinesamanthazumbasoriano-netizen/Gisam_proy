"""Adaptador compatible hacia el modelo DL existente."""
from models.dl_modelo import DEVICE, HIDDEN_SIZE, INPUT_SIZE, MODEL_PATH, OUTPUT_SIZE, ModeloDL, cargar_modelo_dl, predecir_dl, vector_dl, vectorizar_texto

__all__ = ["DEVICE", "HIDDEN_SIZE", "INPUT_SIZE", "MODEL_PATH", "OUTPUT_SIZE", "ModeloDL", "cargar_modelo_dl", "predecir_dl", "vector_dl", "vectorizar_texto"]
