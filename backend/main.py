"""Punto de entrada de GISAM con canales de texto, voz y rostro opcionales."""
from __future__ import annotations

import threading

try:
    from Voz.voz import hablar, escuchar, obtener_ultima_emocion_voz
except ImportError:
    def hablar(texto: str) -> None:
        print("IA:", texto)
    def escuchar() -> str:
        return input("Tú: ").strip().lower()
    def obtener_ultima_emocion_voz() -> dict[str, object]:
        return {"emocion": "neutral", "confianza": 0.0, "valida": False}

try:
    import cv2
    from vision import analizar_rostro
except ImportError:
    cv2 = None
    analizar_rostro = None

from Interaccion.cerebro import responder_hibrido
from models.dl_modelo import cargar_modelo_dl
from models.ml_modelo import cargar_modelo_ml
from Conocimiento_Datos.aprendizaje_social import registrar_feedback
from Conocimiento_Datos.aprendizaje_autonomo import iniciar_aprendizaje_autonomo
from Interaccion.entrenamiento_voz import ejecutar as ejecutar_entrenamiento_voz
from core.modos import descripcion_modo
try:
    from ciclo import loop_entidad
except ImportError:
    loop_entidad = None

USUARIO = "usuario_1"
USAR_CAMARA = False  # Actívalo solo con consentimiento explícito de la persona.

modelo_dl = cargar_modelo_dl()
modelo_ml = cargar_modelo_ml()

def iniciar_camara():
    if not USAR_CAMARA or cv2 is None or analizar_rostro is None:
        return None
    camara = cv2.VideoCapture(0)
    if not camara.isOpened():
        print("Cámara no disponible; se continuará sin análisis facial.")
        camara.release()
        return None
    return camara

def main() -> None:
    global modelo_dl
    camara = iniciar_camara()
    print(f"GISAM iniciado ({descripcion_modo()}). La emoción inferida es orientativa, no un diagnóstico.")
    hablar("Hola, estoy aquí para escucharte. ¿Cómo te sientes hoy?")
    try:
        while True:
            texto = escuchar()
            if not texto:
                continue
            if texto.strip().casefold() in {"salir", "adiós", "adios"}:
                hablar("Hasta luego. Gracias por conversar conmigo.")
                break
            if texto.strip().casefold() in {"modo entrenamiento", "/entrenar", "entrenar modelo"}:
                nuevo_modelo = ejecutar_entrenamiento_voz(hablar, escuchar)
                if nuevo_modelo is not None:
                    modelo_dl = nuevo_modelo
                    hablar("El nuevo modelo está activo para esta conversación.")
                continue
            if texto.strip().casefold() in {"/util", "/útil"}:
                if registrar_feedback(True):
                    hablar("Gracias por indicarlo. Usaré esa valoración para mejorar el estilo de conversación.")
                else:
                    hablar("Aún no hay una respuesta reciente para valorar.")
                continue
            if texto.strip().casefold() in {"/no_util", "/no-útil"}:
                if registrar_feedback(False):
                    hablar("Gracias por decírmelo. Ajustaré ese estilo cuando haya suficiente retroalimentación.")
                else:
                    hablar("Aún no hay una respuesta reciente para valorar.")
                continue

            rostro = None
            if camara is not None and analizar_rostro is not None:
                recibido, frame = camara.read()
                if recibido:
                    rostro = analizar_rostro(frame)
            respuesta = responder_hibrido(
                texto, modelo_dl, modelo_ml, usuario=USUARIO,
                rostro=rostro, voz=obtener_ultima_emocion_voz(),
            )
            hablar(respuesta)
    finally:
        if camara is not None:
            camara.release()
        if cv2 is not None:
            cv2.destroyAllWindows()

if __name__ == "__main__":
    if loop_entidad is not None:
        threading.Thread(target=loop_entidad, daemon=True).start()
    # El aprendizaje corre en segundo plano y respeta el modo de operación.
    iniciar_aprendizaje_autonomo()
    main()
