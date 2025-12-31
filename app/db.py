import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "users.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            family TEXT NOT NULL,
            birth_date TEXT NOT NULL,
            UNIQUE(name, family)
        )
    """)

    conn.commit()
    conn.close()
