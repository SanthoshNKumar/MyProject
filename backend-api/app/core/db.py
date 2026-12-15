"""Optional PostgreSQL persistence for calculations.

Enabled only when DATABASE_URL is set, e.g.
postgresql://calculator:calculator@postgres:5432/calculator
Without it (local runs, unit tests) these functions do nothing.
"""

import logging
import os

import psycopg
from psycopg.rows import dict_row

log = logging.getLogger(__name__)


def _url() -> str | None:
    url = os.getenv("DATABASE_URL", "postgresql://calculator:calculator@127.0.0.1:5432/calculator")
    return url

def save_calculation(operation: str, a: float, b: float, result: float) -> None:
    """Store one calculation. Never raises: a DB outage must not break the calculator."""
    url = _url()
    if not url:
        return
    try:
        with psycopg.connect(url, connect_timeout=3) as conn:
            conn.execute(
                "INSERT INTO calculations (operation, a, b, result) VALUES (%s, %s, %s, %s)",
                (operation, a, b, result),
            )
    except Exception:
        log.exception("Could not save calculation")


def recent_calculations(limit: int = 20) -> list[dict]:
    url = _url()
    if not url:
        return []
    with psycopg.connect(url, connect_timeout=3, row_factory=dict_row) as conn:
        return conn.execute(
            "SELECT id, operation, a, b, result, created_at "
            "FROM calculations ORDER BY id DESC LIMIT %s",
            (limit,),
        ).fetchall()
