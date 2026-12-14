import sqlite3
from contextlib import contextmanager

from app import config


def init_db() -> None:
    """Create and seed the SQLite file on first start."""
    config.DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
    fresh = not config.DATABASE_PATH.exists()
    with connect() as conn:
        if fresh and config.SEED_PATH.exists():
            conn.executescript(config.SEED_PATH.read_text())


@contextmanager
def connect():
    conn = sqlite3.connect(config.DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def rows(sql: str, params: tuple = ()) -> list[dict]:
    with connect() as conn:
        return [dict(r) for r in conn.execute(sql, params).fetchall()]
