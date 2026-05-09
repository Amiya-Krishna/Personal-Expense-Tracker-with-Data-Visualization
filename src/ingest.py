from __future__ import annotations

from pathlib import Path

import pandas as pd

from .categorize import classify_transaction
from .config import DB_PATH
from .models import get_connection, init_db


STANDARD_COLUMNS = ["date", "category", "amount", "payment_method", "description", "note"]


def load_expense_csv(path: Path | str) -> pd.DataFrame:
    df = pd.read_csv(path)
    df.columns = [column.strip().lower().replace(" ", "_") for column in df.columns]

    required = {"date", "amount", "payment_method", "description"}
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"CSV is missing required columns: {', '.join(sorted(missing))}")

    if "category" not in df.columns:
        df["category"] = ""
    if "note" not in df.columns:
        df["note"] = ""

    return df[STANDARD_COLUMNS]


def clean_expense_data(df: pd.DataFrame) -> pd.DataFrame:
    cleaned = df.copy()
    cleaned["date"] = pd.to_datetime(cleaned["date"], errors="coerce")
    cleaned["amount"] = pd.to_numeric(cleaned["amount"], errors="coerce")
    cleaned["description"] = cleaned["description"].astype(str).str.strip()
    cleaned["payment_method"] = cleaned["payment_method"].astype(str).str.strip().str.title()
    cleaned["note"] = cleaned["note"].fillna("").astype(str).str.strip()
    cleaned = cleaned.dropna(subset=["date", "amount"])
    cleaned = cleaned[cleaned["amount"] != 0]

    cleaned["category"] = cleaned.apply(
        lambda row: row["category"]
        if isinstance(row["category"], str) and row["category"].strip()
        else classify_transaction(row["description"], row["amount"]),
        axis=1,
    )
    cleaned["category"] = cleaned["category"].astype(str).str.strip().str.title()
    cleaned["date"] = cleaned["date"].dt.date.astype(str)
    return cleaned.drop_duplicates()


def upsert_transactions(df: pd.DataFrame, db_path: Path = DB_PATH, raw_source: str = "manual_or_csv") -> int:
    init_db(db_path)
    rows_inserted = 0

    with get_connection(db_path) as con:
        category_rows = [(category,) for category in sorted(df["category"].dropna().unique())]
        con.executemany("INSERT OR IGNORE INTO categories(name) VALUES (?)", category_rows)
        category_lookup = {
            name: category_id
            for category_id, name in con.execute("SELECT id, name FROM categories").fetchall()
        }

        for row in df.itertuples(index=False):
            category_id = category_lookup.get(row.category, category_lookup.get("Uncategorized"))
            before = con.total_changes
            con.execute(
                """
                INSERT OR IGNORE INTO transactions
                (tx_date, description, amount, payment_method, account, category_id, raw_source, note)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    row.date,
                    row.description,
                    float(row.amount),
                    row.payment_method,
                    "Manual",
                    category_id,
                    raw_source,
                    row.note,
                ),
            )
            rows_inserted += con.total_changes - before
        con.commit()

    return rows_inserted
