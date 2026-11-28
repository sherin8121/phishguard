import sqlite3
from datetime import datetime, timezone

DB_NAME = "phishguard.db"

def init_db():
    with sqlite3.connect(DB_NAME) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS scans (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                url TEXT NOT NULL,
                score INTEGER NOT NULL,
                risk TEXT NOT NULL,
                scanned_at TEXT NOT NULL
            )
        """)

def save_scan(url, score, risk):
    scanned_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    with sqlite3.connect(DB_NAME) as connection:
        connection.execute(
            "INSERT INTO scans (url, score, risk, scanned_at) VALUES (?, ?, ?, ?)",
            (url, score, risk, scanned_at)
        )

def get_recent_scans(limit=8):
    with sqlite3.connect(DB_NAME) as connection:
        connection.row_factory = sqlite3.Row
        rows = connection.execute(
            "SELECT url, score, risk, scanned_at FROM scans ORDER BY id DESC LIMIT ?",
            (limit,)
        ).fetchall()
    return [dict(row) for row in rows]
