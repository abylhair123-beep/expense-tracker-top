import sqlite3
import os
import logging

DB_FILE = "expense_tracker.db"

logger = logging.getLogger(__name__)


def init_db():
    if not os.path.exists(DB_FILE):
        logger.info("Database not found, creating a new one...")
    else:
        logger.info("Database found, connecting...")

    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        amount REAL NOT NULL,
        category TEXT NOT NULL,
        description TEXT,
        date TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()
    logger.info("Database initialized successfully.")


def get_connection():
    return sqlite3.connect(DB_FILE)