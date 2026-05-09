from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from .config import SAMPLE_CSV_PATH, ensure_directories


CATEGORY_TEMPLATES = {
    "Groceries": ["D-Mart groceries", "Reliance Fresh vegetables", "Local grocery store"],
    "Food & Dining": ["Zomato dinner", "Swiggy lunch", "Cafe coffee"],
    "Transport": ["Uber ride", "Metro card recharge", "Petrol pump"],
    "Bills & Utilities": ["Electricity bill", "Mobile recharge", "Broadband bill"],
    "Shopping": ["Amazon order", "Flipkart purchase", "Myntra clothing"],
    "Entertainment": ["Netflix subscription", "BookMyShow movie", "Spotify premium"],
    "Education": ["Python course fee", "Book purchase", "Online certification"],
    "Health": ["Pharmacy medicine", "Doctor consultation", "Health checkup"],
    "Rent": ["Monthly room rent", "Hostel fee", "Apartment rent"],
    "Savings": ["Monthly SIP", "Emergency fund transfer", "Recurring deposit"],
}

PAYMENT_METHODS = ["UPI", "Credit Card", "Debit Card", "Cash", "Net Banking"]


def create_synthetic_expenses(path: Path = SAMPLE_CSV_PATH, months: int = 6, seed: int = 42) -> pd.DataFrame:
    ensure_directories()
    rng = np.random.default_rng(seed)
    end_date = pd.Timestamp.today().normalize()
    start_date = end_date - pd.DateOffset(months=months)
    dates = pd.date_range(start_date, end_date, freq="D")

    rows = []
    monthly_income = 35000

    for date in dates:
        if date.day == 1:
            rows.append(
                {
                    "date": date.date().isoformat(),
                    "category": "Income",
                    "amount": monthly_income,
                    "payment_method": "Net Banking",
                    "description": "Monthly salary",
                    "note": "Synthetic income record",
                }
            )

        if rng.random() < 0.78:
            category = rng.choice(
                list(CATEGORY_TEMPLATES.keys()),
                p=[0.16, 0.18, 0.14, 0.10, 0.10, 0.08, 0.07, 0.06, 0.06, 0.05],
            )
            base_amount = {
                "Groceries": (250, 1800),
                "Food & Dining": (120, 950),
                "Transport": (80, 1200),
                "Bills & Utilities": (400, 2800),
                "Shopping": (300, 4500),
                "Entertainment": (149, 1500),
                "Education": (250, 3500),
                "Health": (180, 3000),
                "Rent": (6500, 12000),
                "Savings": (1000, 5000),
            }[category]
            rows.append(
                {
                    "date": date.date().isoformat(),
                    "category": category,
                    "amount": -round(float(rng.uniform(*base_amount)), 2),
                    "payment_method": rng.choice(PAYMENT_METHODS),
                    "description": rng.choice(CATEGORY_TEMPLATES[category]),
                    "note": "Synthetic expense record",
                }
            )

        if rng.random() < 0.22:
            category = rng.choice(["Food & Dining", "Transport", "Groceries", "Shopping"])
            base_amount = {
                "Food & Dining": (90, 700),
                "Transport": (50, 500),
                "Groceries": (150, 950),
                "Shopping": (250, 2500),
            }[category]
            rows.append(
                {
                    "date": date.date().isoformat(),
                    "category": category,
                    "amount": -round(float(rng.uniform(*base_amount)), 2),
                    "payment_method": rng.choice(PAYMENT_METHODS),
                    "description": rng.choice(CATEGORY_TEMPLATES[category]),
                    "note": "Synthetic second transaction",
                }
            )

    df = pd.DataFrame(rows).sort_values("date").reset_index(drop=True)
    df.to_csv(path, index=False)
    return df
