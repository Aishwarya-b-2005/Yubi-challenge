import json
import sqlite3
from pathlib import Path
from datetime import datetime, timezone

DEFAULT_DB = Path("data/voiceguard.db")


def get_connection(db_path=DEFAULT_DB):
    path = Path(db_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    return conn


def initialize_db(db_path=DEFAULT_DB):
    with get_connection(db_path) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS audit_events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                source TEXT NOT NULL,
                transcript TEXT NOT NULL,
                status TEXT NOT NULL,
                risk_level TEXT NOT NULL,
                findings_json TEXT NOT NULL
            )
        """)
        conn.commit()


def save_event(transcript, result, source="manual", db_path=DEFAULT_DB):
    initialize_db(db_path)
    created_at = datetime.now(timezone.utc).isoformat()
    with get_connection(db_path) as conn:
        cursor = conn.execute("""
            INSERT INTO audit_events
            (created_at, source, transcript, status, risk_level, findings_json)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            created_at, source, transcript, result["status"],
            result["risk_level"], json.dumps(result["findings"])
        ))
        conn.commit()
        return cursor.lastrowid


def fetch_events(limit=500, db_path=DEFAULT_DB):
    initialize_db(db_path)
    with get_connection(db_path) as conn:
        rows = conn.execute("""
            SELECT id, created_at, source, transcript, status, risk_level, findings_json
            FROM audit_events ORDER BY id DESC LIMIT ?
        """, (int(limit),)).fetchall()
    return [dict(row) for row in rows]
