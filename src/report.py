from __future__ import annotations

from pathlib import Path

import pandas as pd

from .analyze import (
    calculate_kpis,
    category_summary,
    daily_spending_summary,
    monthly_summary,
    payment_method_summary,
)
from .config import OUTPUTS_DIR, REPORTS_DIR, ensure_directories


def export_analysis_tables(df: pd.DataFrame) -> dict[str, Path]:
    ensure_directories()
    paths = {
        "category_summary": OUTPUTS_DIR / "category_summary.csv",
        "monthly_summary": OUTPUTS_DIR / "monthly_summary.csv",
        "payment_method_summary": OUTPUTS_DIR / "payment_method_summary.csv",
        "daily_spending_summary": OUTPUTS_DIR / "daily_spending_summary.csv",
    }
    category_summary(df).to_csv(paths["category_summary"], index=False)
    monthly_summary(df).to_csv(paths["monthly_summary"], index=False)
    payment_method_summary(df).to_csv(paths["payment_method_summary"], index=False)
    daily_spending_summary(df).to_csv(paths["daily_spending_summary"], index=False)
    return paths


def generate_text_report(df: pd.DataFrame, path: Path = REPORTS_DIR / "monthly_expense_report.txt") -> Path:
    ensure_directories()
    kpis = calculate_kpis(df)
    categories = category_summary(df).head(5)
    months = monthly_summary(df)

    lines = [
        "Personal Expense Tracker - Summary Report",
        "=" * 48,
        f"Total Income: Rs. {kpis['total_income']:,.2f}",
        f"Total Spending: Rs. {kpis['total_spent']:,.2f}",
        f"Net Savings: Rs. {kpis['net_savings']:,.2f}",
        f"Average Daily Spending: Rs. {kpis['average_daily_spend']:,.2f}",
        f"Highest Spending Category: {kpis['highest_spending_category']}",
        "",
        "Top Spending Categories:",
    ]

    for row in categories.itertuples(index=False):
        lines.append(f"- {row.category}: Rs. {row.total_spent:,.2f}")

    lines.extend(["", "Monthly Summary:"])
    for row in months.itertuples(index=False):
        lines.append(
            f"- {row.month}: spent Rs. {row.total_spent:,.2f}, "
            f"income Rs. {row.total_income:,.2f}, savings Rs. {row.savings:,.2f}"
        )

    path.write_text("\n".join(lines), encoding="utf-8")
    return path


def export_excel_report(df: pd.DataFrame, path: Path = REPORTS_DIR / "expense_analysis_report.xlsx") -> Path:
    ensure_directories()
    try:
        import openpyxl  # noqa: F401
    except ImportError:
        fallback_path = REPORTS_DIR / "expense_analysis_report_transactions.csv"
        df.to_csv(fallback_path, index=False)
        return fallback_path

    with pd.ExcelWriter(path, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="Transactions", index=False)
        category_summary(df).to_excel(writer, sheet_name="Category Summary", index=False)
        monthly_summary(df).to_excel(writer, sheet_name="Monthly Summary", index=False)
        payment_method_summary(df).to_excel(writer, sheet_name="Payment Methods", index=False)
    return path
