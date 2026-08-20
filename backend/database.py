"""Capa de persistencia preparada para migración a PostgreSQL.

Por ahora GISAM conserva SQLite para desarrollo local. La interfaz evita que
la futura migración contamine las rutas de la API.
"""
from __future__ import annotations
import os

DATABASE_URL = os.getenv('GISAM_DATABASE_URL', '')


def backend_database_mode() -> str:
    return 'postgresql' if DATABASE_URL.startswith(('postgresql://','postgresql+')) else 'sqlite'
