from __future__ import annotations

from pathlib import Path

import pandas as pd

from .config import DB_PATH
from .models import get_connection, init_db


def fetch_transactions(db_path: Path = DB_PATH) -> pd.DataFrame:
    init_db(db_path)
    query = """
        SELECT
            t.tx_date AS date,
            t.description,
            t.amount,
            t.payment_method,
            t.account,
            c.name AS category,
            t.note
        FROM transactions t
        LEFT JOIN categories c ON c.id = t.category_id
        ORDER BY t.tx_date
    """
    with get_connection(db_path) as con:
        df = pd.read_sql_query(query, con, parse_dates=["date"])

    if df.empty:
        return df

    df["month"] = df["date"].dt.to_period("M").astype(str)
    df["day"] = df["date"].dt.date
    df["expense_amount"] = df["amount"].where(df["amount"] < 0, 0).abs()
    df["income_amount"] = df["amount"].where(df["amount"] > 0, 0)
    return df


def category_summary(df: pd.DataFrame) -> pd.DataFrame:
    expenses = df[df["amount"] < 0]
    return (
        expenses.groupby("category", as_index=False)["expense_amount"]
        .sum()
        .sort_values("expense_amount", ascending=False)
        .rename(columns={"expense_amount": "total_spent"})
    )


def monthly_summary(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("month", as_index=False)
        .agg(total_spent=("expense_amount", "sum"), total_income=("income_amount", "sum"))
        .assign(savings=lambda data: data["total_income"] - data["total_spent"])
    )


def payment_method_summary(df: pd.DataFrame) -> pd.DataFrame:
    expenses = df[df["amount"] < 0]
    return (
        expenses.groupby("payment_method", as_index=False)["expense_amount"]
        .sum()
        .sort_values("expense_amount", ascending=False)
        .rename(columns={"expense_amount": "total_spent"})
    )


def daily_spending_summary(df: pd.DataFrame) -> pd.DataFrame:
    expenses = df[df["amount"] < 0]
    return (
        expenses.groupby("day", as_index=False)["expense_amount"]
        .sum()
        .rename(columns={"expense_amount": "daily_spent"})
    )


def calculate_kpis(df: pd.DataFrame) -> dict[str, float | str]:
    total_spent = float(df["expense_amount"].sum()) if not df.empty else 0.0
    total_income = float(df["income_amount"].sum()) if not df.empty else 0.0
    average_daily_spend = float(daily_spending_summary(df)["daily_spent"].mean()) if not df.empty else 0.0
    cat_summary = category_summary(df) if not df.empty else pd.DataFrame()
    highest_category = cat_summary.iloc[0]["category"] if not cat_summary.empty else "No expenses"

    return {
        "total_spent": total_spent,
        "total_income": total_income,
        "net_savings": total_income - total_spent,
        "average_daily_spend": average_daily_spend,
        "highest_spending_category": highest_category,
    }
