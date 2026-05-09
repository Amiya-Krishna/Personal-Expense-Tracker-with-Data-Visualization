# Personal Expense Tracker with Data Visualization

A professional Python portfolio project that tracks personal expenses, stores transactions in SQLite, analyzes spending patterns, visualizes insights, and exports monthly reports.

## Project Overview

This project simulates a real personal finance analytics workflow without needing bank API access. It supports synthetic data generation, CSV ingestion, data cleaning, rule-based categorization, SQLite storage, visual analysis, a Streamlit dashboard, and report exports.

## Problem Statement

Many students, employees, freelancers, families, and small businesses spend money without a clear view of where it goes. This tracker helps users understand spending behavior, control budgets, identify high-spend categories, and improve savings decisions.

## Industry Relevance

This project maps directly to Python Developer, Data Analyst, Business Analyst, Automation, and Finance-related roles. It demonstrates data cleaning, schema design, automation, visualization, dashboarding, and storytelling with data.

## Features

- Synthetic expense dataset creation
- Manual or CSV transaction ingestion
- SQLite database storage
- Rule-based auto-categorization
- Category-wise spending analysis
- Monthly spending and savings trends
- Payment method analysis
- Daily spending trend analysis
- Professional Streamlit dashboard
- CSV, Excel, text report, and PNG chart exports
- GitHub-ready documentation and images

## Tech Stack

- Python
- Pandas
- NumPy
- SQLite
- Matplotlib
- Seaborn
- Plotly
- Streamlit
- OpenPyXL

## Folder Structure

```text
Personal-Expense-Tracker-Visualization/
├── data/
├── db/
├── notebooks/
├── src/
├── outputs/
├── images/
├── reports/
├── docs/
├── README.md
├── requirements.txt
├── .gitignore
├── app_streamlit.py
└── main.py
```

## Installation

### Windows

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

### Mac/Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## How to Run

Generate synthetic data, SQLite records, charts, CSV outputs, and reports:

```bash
python main.py
```

Run the interactive dashboard:

```bash
streamlit run app_streamlit.py
```

## Sample Outputs

After running `python main.py`, the project creates:

- `data/synthetic_expenses.csv`
- `db/expenses.db`
- `outputs/category_summary.csv`
- `outputs/monthly_summary.csv`
- `outputs/payment_method_summary.csv`
- `outputs/daily_spending_summary.csv`
- `reports/monthly_expense_report.txt`
- `reports/expense_analysis_report.xlsx`
- chart images inside `images/`

## Visualizations

### Category-wise Spending

![Category-wise Spending](images/category_wise_spending.png)

### Monthly Spending Trend

![Monthly Spending Trend](images/monthly_spending_trend.png)

### Payment Method Analysis

![Payment Method Analysis](images/payment_method_analysis.png)

### Daily Spending Trend

![Daily Spending Trend](images/daily_spending_trend.png)

## Dashboard Preview

Run the Streamlit app and capture screenshots of:

- KPI cards
- category-wise spending chart
- payment method split
- monthly spending and savings trend
- daily spending trend
- filtered transactions table

Save dashboard screenshots in `images/` and add them here:


## Data Columns

The CSV format supports:

| Column | Description |
|---|---|
| date | Transaction date |
| category | Expense or income category |
| amount | Negative for expense, positive for income |
| payment_method | UPI, cash, card, net banking |
| description | Transaction description |
| note | Optional user note |

## Learning Outcomes

By building this project, you demonstrate:

- Python project structuring
- Pandas data cleaning
- SQLite database usage
- Financial KPI calculation
- Data visualization
- Streamlit dashboard development
- Report generation
- GitHub documentation
- Portfolio storytelling

## Interview Summary

I built a Python-based personal expense tracker that reads transactions from CSV or synthetic data, cleans and stores them in SQLite, analyzes category-wise and monthly spending, creates charts, and exports reports. The project also includes a Streamlit dashboard for interactive personal finance analysis.

## Future Enhancements

- Budget alerts
- Recurring expense detection
- OCR receipt scanning
- ML-based categorization
- Email report automation
- Multi-currency support


## 👨‍💻 Author

Amiya Krishna Chaurasiya

GitHub: https://github.com/Amiya-Krishna

LinkedIn: www.linkedin.com/in/amiya-krishna

⭐ Support

If you like this project:

⭐ Star the repository
🍴 Fork it
🚀 Share with others