import sqlite3
from datetime import datetime, timezone

DB_PATH = "/data/jarvis_memory.db"

def initialize():
    with sqlite3.connect(DB_PATH) as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS observations (
                id INTEGER PRIMARY KEY,
                entity_id TEXT NOT NULL,
                previous TEXT,
                current TEXT,
                observed_at TEXT NOT NULL
            )
        """)

def save_observations(observations):
    if not observations:
        return 0

    with sqlite3.connect(DB_PATH) as db:
        db.executemany(
            """INSERT INTO observations
               (entity_id, previous, current, observed_at)
               VALUES (?, ?, ?, ?)""",
            [
                (
                    item["entity_id"],
                    str(item.get("previous")),
                    str(item.get("current")),
                    item.get("observed_at")
                    or datetime.now(timezone.utc).isoformat(),
                )
                for item in observations
            ],
        )
    return len(observations)
