"""SQLite database setup and transaction storage."""
import sqlite3
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DB_PATH = PROJECT_ROOT / "data" / "pocketledger.db"


def get_connection(db_path=DEFAULT_DB_PATH):
    """Open a SQLite connection and return rows that can be accessed by name."""
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database(db_path=DEFAULT_DB_PATH):
    """Create the transactions table if it does not already exist."""
    with get_connection(db_path) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                transaction_type TEXT NOT NULL
                    CHECK (transaction_type IN ('income', 'expense')),
                amount REAL NOT NULL CHECK (amount > 0),
                description TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT (datetime('now', 'localtime'))
            )
        """)
        connection.commit()


def add_transaction(transaction_type, amount, description, db_path=DEFAULT_DB_PATH):
    """Save one income or expense transaction."""
    if transaction_type not in ("income", "expense"):
        raise ValueError("Transaction type must be income or expense.")
    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")
    if not description.strip():
        raise ValueError("Description cannot be empty.")

    with get_connection(db_path) as connection:
        cursor = connection.execute(
            """INSERT INTO transactions
               (transaction_type, amount, description)
               VALUES (?, ?, ?)""",
            (transaction_type, round(float(amount), 2), description.strip())
        )
        connection.commit()
        return cursor.lastrowid


def get_all_transactions(db_path=DEFAULT_DB_PATH):
    """Return all transactions, newest first."""
    with get_connection(db_path) as connection:
        rows = connection.execute(
            "SELECT * FROM transactions ORDER BY created_at DESC, id DESC"
        ).fetchall()
    return [dict(row) for row in rows]


def get_transactions_between(start, end, db_path=DEFAULT_DB_PATH):
    """Return transactions whose local date/time is within [start, end)."""
    with get_connection(db_path) as connection:
        rows = connection.execute(
            """SELECT * FROM transactions
               WHERE created_at >= ? AND created_at < ?
               ORDER BY created_at DESC, id DESC""",
            (start, end)
        ).fetchall()
    return [dict(row) for row in rows]


def get_totals(db_path=DEFAULT_DB_PATH, start=None, end=None):
    """Return income, expense and balance totals, optionally for a date range."""
    query = """
        SELECT
            COALESCE(SUM(CASE WHEN transaction_type='income' THEN amount ELSE 0 END), 0) AS income,
            COALESCE(SUM(CASE WHEN transaction_type='expense' THEN amount ELSE 0 END), 0) AS expense
        FROM transactions
    """
    params = []
    if start is not None and end is not None:
        query += " WHERE created_at >= ? AND created_at < ?"
        params = [start, end]

    with get_connection(db_path) as connection:
        row = connection.execute(query, params).fetchone()

    income = round(row["income"], 2)
    expense = round(row["expense"], 2)
    return {
        "income": income,
        "expense": expense,
        "balance": round(income - expense, 2)
    }
