from __future__ import annotations

import sqlite3
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

import config

router = APIRouter(prefix="/community", tags=["community"])


class PostRequest(BaseModel):
    user_id: str = Field(min_length=1, max_length=128)
    text: str = Field(min_length=1, max_length=2000)


def db():
    config.DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(config.DB_PATH, timeout=10)


def init_community():
    with db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS comunidad_posts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                usuario_id TEXT NOT NULL,
                texto TEXT NOT NULL,
                estado TEXT NOT NULL DEFAULT 'pendiente',
                creado_en TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)


@router.get("/posts")
def posts(limit: int = 30):
    limit = max(1, min(100, limit))
    with db() as conn:
        rows = conn.execute(
            """SELECT id, usuario_id, texto, creado_en
               FROM comunidad_posts
               WHERE estado='aprobado'
               ORDER BY id DESC LIMIT ?""",
            (limit,),
        ).fetchall()
    return {"posts": [
        {"id": r[0], "user_id": r[1], "text": r[2], "created_at": r[3]}
        for r in rows
    ]}


@router.post("/posts")
def create_post(req: PostRequest):
    # Moderación real se conectará en la siguiente capa.
    # Nunca publicamos directamente contenido no moderado.
    with db() as conn:
        cur = conn.execute(
            "INSERT INTO comunidad_posts(usuario_id, texto) VALUES (?, ?)",
            (req.user_id, req.text),
        )
        return {"id": cur.lastrowid, "status": "pendiente"}
