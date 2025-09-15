import sqlite3
from contextlib import contextmanager
from .settings import get

DB_FILE = get()["DB_PATH"]

# create table on first run
def _init_schema():
    with sqlite3.connect(DB_FILE) as conn:
        conn.execute(
            """CREATE TABLE IF NOT EXISTS api_usage (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   username TEXT,
                   prompt_tokens INTEGER,
                   completion_tokens INTEGER,
                   total_tokens INTEGER,
                   cost_usd REAL,
                   ts TIMESTAMP DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
               );"""
        )

_init_schema()

@contextmanager
def connection():
    conn = sqlite3.connect(DB_FILE, check_same_thread=False)
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()
