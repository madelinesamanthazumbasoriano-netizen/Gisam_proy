"""Migrate the legacy state DB into the new SQLAlchemy database.

Usage:
  GISAM_DATABASE_URL='postgresql+psycopg://...' python scripts/migrate_legacy_state.py

This intentionally does not migrate chat content or ML/DL training data.
Review before production use.
"""
from __future__ import annotations

import sqlite3
from pathlib import Path

from sqlalchemy import select
from db.database import SessionLocal
from db.models import Base, User, TreeState, Mission, Friendship

LEGACY = Path(__file__).resolve().parents[1] / "data" / "gisam_state.db"


def main():
    if not LEGACY.exists():
        print("No legacy state database found:", LEGACY)
        return
    legacy = sqlite3.connect(LEGACY)
    legacy.row_factory = sqlite3.Row
    Base.metadata.create_all(bind=SessionLocal.kw["bind"])

    with SessionLocal() as session:
        for r in legacy.execute("SELECT * FROM profiles"):
            session.merge(User(
                id=r["user_id"], display_name=r["display_name"],
                bio=r["bio"], avatar=r["avatar"]
            ))
        for r in legacy.execute("SELECT * FROM tree_state"):
            session.merge(TreeState(
                user_id=r["user_id"], level=r["level"], xp=r["xp"],
                xp_required=r["xp_required"], water=r["water"],
                health=r["health"], happiness=r["happiness"]
            ))
        for r in legacy.execute("SELECT * FROM missions"):
            if not session.get(Mission, r["id"]):
                session.add(Mission(
                    id=r["id"], user_id=r["user_id"], title=r["title"],
                    xp_reward=r["xp_reward"], completed=bool(r["completed"])
                ))
        for r in legacy.execute("SELECT * FROM friendships"):
            session.merge(Friendship(
                user_id=r["user_id"], friend_id=r["friend_id"], status=r["status"]
            ))
        session.commit()
    legacy.close()
    print("Legacy state migration complete.")


if __name__ == "__main__":
    main()
