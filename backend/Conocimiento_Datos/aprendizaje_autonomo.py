"""Ciclo autónomo de aprendizaje de GISAM.

El ciclo puede:
- actualizar fuentes psicológicas educativas de una lista permitida;
- incorporar automáticamente esas fuentes al índice temático;
- reentrenar ML y DL únicamente con ejemplos locales previamente validados;
- evitar reentrenamientos innecesarios mediante una huella del dataset;
- registrar cada ciclo para que el aprendizaje sea auditable.

El contenido web nunca se convierte directamente en etiquetas de respuesta,
tratamientos, diagnósticos ni reglas de crisis.
"""
from __future__ import annotations

import hashlib
import json
import threading
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import config

_BLOQUEO = threading.Lock()
_CONTROL = threading.Lock()
_DETENIDO = threading.Event()
_HILO: threading.Thread | None = None



def _ruta_estado() -> Path:
    return config.MODELS_DIR / "aprendizaje_autonomo.json"


def _huella_dataset() -> str:
    """Calcula una huella estable del dataset local validado."""
    ruta = Path(__file__).resolve().parent.parent / "Interaccion" / "datos_entrenamiento.json"
    if not ruta.is_file():
        return ""
    try:
        return hashlib.sha256(ruta.read_bytes()).hexdigest()
    except OSError:
        return ""


def _cargar_estado() -> dict[str, Any]:
    ruta = _ruta_estado()
    if not ruta.is_file():
        return {}
    try:
        objeto: object = json.loads(ruta.read_text(encoding="utf-8"))
    except (OSError, ValueError, json.JSONDecodeError):
        return {}
    return objeto if isinstance(objeto, dict) else {}


def _guardar_estado(estado: dict[str, Any]) -> None:
    ruta = _ruta_estado()
    ruta.parent.mkdir(parents=True, exist_ok=True)
    temporal = ruta.with_suffix(".tmp")
    temporal.write_text(
        json.dumps(estado, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    temporal.replace(ruta)


def ejecutar_ciclo() -> dict[str, Any]:
    """Ejecuta una ronda de adquisición y entrenamiento seguro."""
    if not _BLOQUEO.acquire(blocking=False):
        return {"estado": "ocupado"}

    try:
        resultados: dict[str, Any] = {
            "iniciado_en": datetime.now(timezone.utc).isoformat(),
        }

        # 1. Adquisición de conocimiento educativo.
        if config.WEB_LEARNING_ENABLED:
            from Conocimiento_Datos.conocimiento_web import (
                actualizar_fuentes,
                aprobar_fuentes_de_lista_permitida,
            )

            resultados["web"] = actualizar_fuentes()
            resultados["fuentes_aprobadas"] = aprobar_fuentes_de_lista_permitida()

        # 2. Índice temático: clasifica documentos, no estados clínicos.
        if config.WEB_AUTO_TRAIN_INDEX:
            try:
                from models.modelo_conocimiento import entrenar_indice_desde_fuentes

                indice = entrenar_indice_desde_fuentes()
                resultados["indice"] = indice
            except (OSError, ValueError, RuntimeError) as error:
                resultados["indice"] = {"entrenado": False, "error": type(error).__name__}

        # 3. Modelos conversacionales: solo dataset local validado.
        huella = _huella_dataset()
        estado = _cargar_estado()
        huella_anterior = estado.get("dataset_huella")

        if config.AUTO_TRAIN_LOCAL_MODELS and huella and huella != huella_anterior:
            try:
                from Interaccion.entrenamiento import entrenar_modelo

                _, metadatos_dl = entrenar_modelo(epochs=config.AUTO_TRAIN_DL_EPOCHS)
                resultados["dl"] = metadatos_dl
            except (OSError, ValueError, RuntimeError) as error:
                resultados["dl"] = {"entrenado": False, "error": type(error).__name__}

            try:
                from Interaccion.entrenamiento import cargar_ejemplos
                from models.ml_modelo import entrenar_ml, guardar_modelo_ml

                ejemplos = cargar_ejemplos()
                if len(ejemplos) >= config.AUTO_TRAIN_MIN_EXAMPLES:
                    x = []
                    y = []
                    from models.ml_modelo import extraer_features

                    for ejemplo in ejemplos:
                        x.append(extraer_features(ejemplo["texto"], ejemplo["emocion"]))
                        y.append(ejemplo["tipo"])

                    modelo_ml = entrenar_ml(x, y)
                    guardar_modelo_ml(modelo_ml, ejemplos=len(ejemplos))
                    resultados["ml"] = {"entrenado": True, "ejemplos": len(ejemplos)}
                else:
                    resultados["ml"] = {
                        "entrenado": False,
                        "motivo": "ejemplos insuficientes",
                        "ejemplos": len(ejemplos),
                    }
            except (OSError, ValueError, RuntimeError) as error:
                resultados["ml"] = {"entrenado": False, "error": type(error).__name__}

            estado["dataset_huella"] = huella

        estado["ultimo_ciclo"] = datetime.now(timezone.utc).isoformat()
        estado["ultimo_resultado"] = resultados
        _guardar_estado(estado)
        resultados["finalizado_en"] = datetime.now(timezone.utc).isoformat()
        return resultados
    finally:
        _BLOQUEO.release()


def ciclo_autonomo() -> None:
    """Mantiene el aprendizaje periódico mientras GISAM esté ejecutándose."""
    if not config.AUTO_LEARNING_ENABLED:
        return

    intervalo = max(300, int(config.AUTO_LEARNING_INTERVAL_SECONDS))

    while not _DETENIDO.is_set():
        try:
            resultado = ejecutar_ciclo()
            print(f"[GISAM][aprendizaje] {resultado.get('estado', 'completado')}")
        except Exception as error:
            # El aprendizaje nunca debe tumbar la conversación principal.
            print(f"[GISAM][aprendizaje] error: {type(error).__name__}")

        _DETENIDO.wait(intervalo)


def iniciar_aprendizaje_autonomo() -> threading.Thread | None:
    """Inicia el ciclo en segundo plano y devuelve su hilo."""
    global _HILO
    if not config.AUTO_LEARNING_ENABLED:
        return None

    with _CONTROL:
        if _HILO is not None and _HILO.is_alive():
            return _HILO
        _DETENIDO.clear()
        _HILO = threading.Thread(
            target=ciclo_autonomo,
            name="gisam-aprendizaje",
            daemon=True,
        )
        _HILO.start()
        return _HILO


def detener_aprendizaje_autonomo() -> None:
    """Solicita la parada del ciclo periódico."""
    _DETENIDO.set()


def estado_automatizacion() -> dict[str, Any]:
    """Estado seguro para health checks; nunca incluye conversaciones ni claves."""
    estado = _cargar_estado()
    hilo_activo = _HILO is not None and _HILO.is_alive()
    return {
        "enabled": config.AUTO_LEARNING_ENABLED,
        "running": hilo_activo,
        "last_cycle": estado.get("ultimo_ciclo"),
    }
