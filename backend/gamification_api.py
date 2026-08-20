from __future__ import annotations

import sqlite3
from fastapi import APIRouter
from pydantic import BaseModel, Field
import config

router = APIRouter(prefix="/gamification", tags=["gamification"])


def db():
    config.DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(config.DB_PATH, timeout=10)


def init_gamification():
    with db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS inventario_usuario (
                usuario_id TEXT NOT NULL,
                item_id TEXT NOT NULL,
                cantidad INTEGER NOT NULL DEFAULT 1,
                PRIMARY KEY(usuario_id, item_id)
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS monedas_usuario (
                usuario_id TEXT PRIMARY KEY,
                monedas INTEGER NOT NULL DEFAULT 0
            )
        """)


class RewardRequest(BaseModel):
    user_id: str = Field(min_length=1, max_length=128)
    coins: int = Field(ge=0, le=10000)


@router.get("/wallet/{user_id}")
def wallet(user_id: str):
    with db() as conn:
        row = conn.execute(
            "SELECT monedas FROM monedas_usuario WHERE usuario_id=?",
            (user_id,),
        ).fetchone()
        if row is None:
            conn.execute(
                "INSERT INTO monedas_usuario(usuario_id) VALUES (?)", (user_id,)
            )
            return {"coins": 0}
    return {"coins": row[0]}


@router.post("/reward")
def reward(req: RewardRequest):
    with db() as conn:
        conn.execute(
            """INSERT INTO monedas_usuario(usuario_id, monedas)
               VALUES (?, ?)
               ON CONFLICT(usuario_id) DO UPDATE SET monedas=monedas+excluded.monedas""",
            (req.user_id, req.coins),
        )
        row = conn.execute(
            "SELECT monedas FROM monedas_usuario WHERE usuario_id=?",
            (req.user_id,),
        ).fetchone()
    return {"coins": row[0]}
