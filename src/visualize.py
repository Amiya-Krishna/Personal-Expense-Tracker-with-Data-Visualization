from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns

from .analyze import category_summary, daily_spending_summary, monthly_summary, payment_method_summary
from .config import IMAGES_DIR, ensure_directories


CHART_STYLE = {
    "axes.facecolor": "#ffffff",
    "figure.facecolor": "#ffffff",
    "axes.edgecolor": "#d7dee8",
    "grid.color": "#e8edf3",
    "axes.labelcolor": "#172033",
    "xtick.color": "#334155",
    "ytick.color": "#334155",
    "text.color": "#172033",
}


def _setup_plot() -> None:
    sns.set_theme(style="whitegrid", rc=CHART_STYLE)


def save_category_bar_chart(df, path: Path = IMAGES_DIR / "category_wise_spending.png") -> Path:
    ensure_directories()
    _setup_plot()
    data = category_summary(df)
    plt.figure(figsize=(11, 6))
    sns.barplot(data=data, x="total_spent", y="category", palette="viridis", hue="category", legend=False)
    plt.title("Category-wise Spending", fontsize=16, weight="bold")
    plt.xlabel("Amount Spent")
    plt.ylabel("Category")
    plt.tight_layout()
    plt.savefig(path, dpi=180)
    plt.close()
    return path


def save_monthly_line_chart(df, path: Path = IMAGES_DIR / "monthly_spending_trend.png") -> Path:
    ensure_directories()
    _setup_plot()
    data = monthly_summary(df)
    plt.figure(figsize=(11, 6))
    sns.lineplot(data=data, x="month", y="total_spent", marker="o", linewidth=3, color="#2563eb")
    plt.title("Monthly Spending Trend", fontsize=16, weight="bold")
    plt.xlabel("Month")
    plt.ylabel("Total Spent")
    plt.xticks(rotation=35)
    plt.tight_layout()
    plt.savefig(path, dpi=180)
    plt.close()
    return path


def save_payment_method_pie_chart(df, path: Path = IMAGES_DIR / "payment_method_analysis.png") -> Path:
    ensure_directories()
    _setup_plot()
    data = payment_method_summary(df)
    plt.figure(figsize=(8, 8))
    plt.pie(
        data["total_spent"],
        labels=data["payment_method"],
        autopct="%1.1f%%",
        startangle=140,
        colors=sns.color_palette("Set2", len(data)),
        wedgeprops={"edgecolor": "white", "linewidth": 1.5},
    )
    plt.title("Payment Method Analysis", fontsize=16, weight="bold")
    plt.tight_layout()
    plt.savefig(path, dpi=180)
    plt.close()
    return path


def save_daily_spending_chart(df, path: Path = IMAGES_DIR / "daily_spending_trend.png") -> Path:
    ensure_directories()
    _setup_plot()
    data = daily_spending_summary(df)
    plt.figure(figsize=(12, 6))
    sns.lineplot(data=data, x="day", y="daily_spent", color="#059669", linewidth=2)
    plt.title("Daily Spending Trend", fontsize=16, weight="bold")
    plt.xlabel("Date")
    plt.ylabel("Daily Spend")
    plt.xticks(rotation=35)
    plt.tight_layout()
    plt.savefig(path, dpi=180)
    plt.close()
    return path


def save_all_charts(df) -> list[Path]:
    return [
        save_category_bar_chart(df),
        save_monthly_line_chart(df),
        save_payment_method_pie_chart(df),
        save_daily_spending_chart(df),
    ]
