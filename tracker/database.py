import sqlite3
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DB_PATH = PROJECT_ROOT / "data" / "expenses.db"
FALLBACK_DB_PATH = Path.home() / ".expense_tracker" / "expenses.db"

def _resolve_db_path():
    """Return a writable database path, falling back to the home folder if needed."""
    try:
        DEFAULT_DB_PATH.parent.mkdir(parents=True, exist_ok=True)
        return DEFAULT_DB_PATH
    except OSError:
        FALLBACK_DB_PATH.parent.mkdir(parents=True, exist_ok=True)
        return FALLBACK_DB_PATH

def get_connection():
    """Returns a connection to the SQLite database."""
    db_path = _resolve_db_path()
    return sqlite3.connect(str(db_path))

def initialize_db():
    """Creates the entries table if it doesn't exist."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS entries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                type TEXT NOT NULL,
                category TEXT NOT NULL,
                amount REAL NOT NULL
            )
        """)
        conn.commit()

def add_entry(date_str, entry_type, category, amount):
    """Inserts a new income or expense entry into the database."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO entries (date, type, category, amount)
            VALUES (?, ?, ?, ?)
        """, (date_str, entry_type, category, amount))
        conn.commit()

def get_all_entries():
    """Fetches all records ordered by date."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT date, type, category, amount FROM entries ORDER BY date DESC")
        return cursor.fetchall()