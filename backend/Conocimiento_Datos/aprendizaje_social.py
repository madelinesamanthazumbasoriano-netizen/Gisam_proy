"""Aprendizaje local y auditable a partir de retroalimentación explícita.

No guarda el texto de la persona ni ajusta modelos clínicos automáticamente.
Solo aprende qué estilo de conversación fue percibido como útil.
"""
from __future__ import annotations

import sqlite3
import config

ESTRATEGIAS = ("pregunta_abierta", "paso_pequeno", "validacion")
_pendiente: tuple[str, str] | None = None

def _conexion() -> sqlite3.Connection:
    db = sqlite3.connect(config.DB_PATH, timeout=10)
    db.execute("PRAGMA busy_timeout = 10000")
    return db

def inicializar() -> None:
    with _conexion() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS feedback_social (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                emocion TEXT NOT NULL,
                estrategia TEXT NOT NULL,
                util INTEGER NOT NULL CHECK(util IN (0, 1)),
                creado_en TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)

def registrar_respuesta(emocion: str, estrategia: str) -> None:
    global _pendiente
    _pendiente = (emocion, estrategia)

def registrar_feedback(util: bool) -> bool:
    """Registra una valoración voluntaria para la última respuesta enviada."""
    global _pendiente
    if _pendiente is None:
        return False
    inicializar()
    emocion, estrategia = _pendiente
    with _conexion() as db:
        db.execute(
            "INSERT INTO feedback_social (emocion, estrategia, util) VALUES (?, ?, ?)",
            (emocion, estrategia, int(util)),
        )
    _pendiente = None
    return True

def mejor_estrategia(emocion: str) -> str:
    """Elige con suavizado estadístico; no cambia por una única valoración."""
    inicializar()
    with _conexion() as db:
        filas = db.execute("""
            SELECT estrategia, COUNT(*) AS total, SUM(util) AS utiles
            FROM feedback_social WHERE emocion = ? GROUP BY estrategia
        """, (emocion,)).fetchall()
    datos = {estrategia: (total, utiles or 0) for estrategia, total, utiles in filas}
    # Al menos tres opiniones de una estrategia antes de que desplace el valor seguro.
    candidatos = [e for e in ESTRATEGIAS if datos.get(e, (0, 0))[0] >= 3]
    if not candidatos:
        return "pregunta_abierta"
    return max(candidatos, key=lambda e: (datos[e][1] + 1) / (datos[e][0] + 2))
