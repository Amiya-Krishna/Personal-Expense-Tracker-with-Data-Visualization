import sqlite3
from pathlib import Path

from .config import DB_PATH, ensure_directories


BASE_CATEGORIES = [
    "Groceries",
    "Food & Dining",
    "Transport",
    "Bills & Utilities",
    "Shopping",
    "Entertainment",
    "Education",
    "Health",
    "Rent",
    "Income",
    "Savings",
    "Uncategorized",
]


def get_connection(db_path: Path = DB_PATH) -> sqlite3.Connection:
    ensure_directories()
    con = sqlite3.connect(db_path)
    con.execute("PRAGMA journal_mode=MEMORY")
    return con


def init_db(db_path: Path = DB_PATH) -> None:
    ensure_directories()
    with get_connection(db_path) as con:
        con.executescript(
            """
            PRAGMA foreign_keys=ON;

            CREATE TABLE IF NOT EXISTS categories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                parent TEXT
            );

            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tx_date TEXT NOT NULL,
                description TEXT NOT NULL,
                amount REAL NOT NULL,
                payment_method TEXT NOT NULL,
                account TEXT DEFAULT 'Manual',
                category_id INTEGER,
                raw_source TEXT,
                note TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(tx_date, description, amount, payment_method),
                FOREIGN KEY(category_id) REFERENCES categories(id)
            );

            CREATE TABLE IF NOT EXISTS budgets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                month TEXT NOT NULL,
                category_name TEXT NOT NULL,
                limit_amount REAL NOT NULL,
                UNIQUE(month, category_name)
            );
            """
        )

        con.executemany(
            "INSERT OR IGNORE INTO categories(name) VALUES (?)",
            [(category,) for category in BASE_CATEGORIES],
        )
        con.commit()
