# Personal Expense Tracker with Data Visualization - Complete Guide

## 1. Project Explanation

A personal expense tracker is a system that records money coming in and going out, then converts those records into useful summaries and charts. It solves the common problem of not knowing where money is spent each month.

For individuals, students, employees, families, freelancers, and small businesses, expense tracking helps with budgeting, savings, spending control, reimbursements, tax preparation, and financial planning. Python helps by cleaning transaction data, grouping expenses, calculating summaries, detecting overspending, and generating charts automatically.

Simple explanation: the project stores expense records and shows clear charts so users can understand their spending habits.

Technical explanation: the project ingests CSV or synthetic transactions, normalizes the data with Pandas, stores it in SQLite, applies rule-based categorization, computes KPIs, creates visualizations, and exports reports.

Workflow: expense data entry -> data storage -> data cleaning -> category-wise analysis -> monthly analysis -> visualization -> report generation.

## 2. Tech Stack Options

Option A: Easy
- Tools: Python, CSV, Pandas, Matplotlib
- Difficulty: Beginner
- Output: CSV summaries and static charts

Option B: Intermediate
- Tools: Python, Pandas, NumPy, SQLite, Seaborn, Matplotlib, Streamlit
- Difficulty: Student-friendly and professional
- Output: database, dashboard, charts, reports

Option C: Advanced
- Tools: Python, SQLAlchemy, Streamlit, Plotly, scikit-learn, OCR, scheduled alerts
- Difficulty: Advanced
- Output: ML categorization, receipt scanning, automation

Best student option: Option B, because it is realistic, GitHub-friendly, and suitable for Python, Data Analyst, Business Analyst, Automation, and Finance roles.

## 3. Project Architecture

Input:
- date
- category
- amount
- payment method
- description/note

Processing:
- read expense data
- clean dates and amounts
- auto-categorize missing categories
- store transactions in SQLite
- group by category and month
- calculate KPIs
- generate visualizations

Output:
- category-wise spending
- monthly spending trend
- payment method analysis
- daily spending trend
- CSV, Excel, and text reports

Architecture diagram:

```text
CSV / Manual / Synthetic Data
          |
          v
   Pandas Cleaning Layer
          |
          v
 Rule-based Categorization
          |
          v
      SQLite Database
          |
          v
 Analysis + KPIs + Reports
          |
          v
 Streamlit Dashboard + Saved Charts
```

## 4. Implementation Plan

Phase 1: Setup
- What: install Python and create a virtual environment.
- Why: keeps dependencies clean.
- Output: working Python environment.
- Mistake: installing packages globally and mixing versions.

Phase 2: Folder creation
- What: create data, src, images, outputs, reports, docs.
- Why: clean GitHub structure.
- Output: professional repository layout.
- Mistake: keeping all files in one folder.

Phase 3: Expense CSV creation
- What: generate synthetic expenses.
- Why: students do not need real bank data.
- Output: `data/synthetic_expenses.csv`.
- Mistake: using inconsistent column names.

Phase 4: Data loading
- What: read CSV using Pandas.
- Why: converts raw files into DataFrames.
- Output: loaded expense table.
- Mistake: ignoring missing columns.

Phase 5: Data cleaning
- What: convert dates, amounts, categories.
- Why: analysis needs consistent values.
- Output: clean transactions.
- Mistake: not handling invalid dates.

Phase 6: Category analysis
- What: group spending by category.
- Why: identifies where money goes.
- Output: category summary CSV and chart.
- Mistake: mixing income with expenses.

Phase 7: Monthly trend analysis
- What: group expenses by month.
- Why: reveals spending changes over time.
- Output: monthly trend chart.
- Mistake: grouping by raw date instead of month.

Phase 8: Visualization
- What: create bar, line, pie, and daily trend charts.
- Why: visual insights are easier to understand.
- Output: PNG files in `images/`.
- Mistake: not saving charts for README.

Phase 9: Report generation
- What: export CSV, Excel, and text reports.
- Why: makes results shareable.
- Output: files in `outputs/` and `reports/`.
- Mistake: only printing results to terminal.

Phase 10: GitHub upload
- What: initialize Git, commit, push.
- Why: proof of work.
- Output: public portfolio repository.
- Mistake: forgetting README screenshots.

## 5. Folder Structure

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

`data/` stores input CSV files. `db/` stores SQLite database files. `src/` contains reusable Python modules. `outputs/` contains analysis CSVs. `images/` contains saved charts for GitHub README. `reports/` contains text and Excel reports. `docs/` contains learning notes and project explanation.

## 6. Installation Guide

Windows:

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

Mac/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 7. Full Project Code

The complete working code is included in:
- `main.py`
- `app_streamlit.py`
- `src/data_generator.py`
- `src/ingest.py`
- `src/categorize.py`
- `src/models.py`
- `src/analyze.py`
- `src/visualize.py`
- `src/report.py`

Run `python main.py` to create synthetic data, store it in SQLite, generate charts, and export reports.

## 8. Virtual Simulation

The project simulates real personal finance tracking by creating synthetic transactions across categories like groceries, food, transport, bills, shopping, education, health, rent, savings, and income. The system assigns categories, groups expenses by category and month, identifies high spending areas, generates charts, and produces final insights.

Screenshots to capture:
- Streamlit dashboard overview
- category-wise bar chart
- monthly spending line chart
- payment method pie chart
- daily spending trend
- final report output

## 9. How to Run

Generate data and outputs:

```bash
python main.py
```

Run dashboard:

```bash
streamlit run app_streamlit.py
```

Expected output:
- `data/synthetic_expenses.csv`
- `db/expenses.db`
- `images/category_wise_spending.png`
- `images/monthly_spending_trend.png`
- `images/payment_method_analysis.png`
- `images/daily_spending_trend.png`
- `outputs/*.csv`
- `reports/monthly_expense_report.txt`
- `reports/expense_analysis_report.xlsx`

## 10. GitHub Upload Steps

Recommended repo name: `personal-expense-tracker-visualization`

Description: Python personal finance tracker with CSV ingestion, SQLite storage, analytics, Streamlit dashboard, and saved data visualizations.

Tags: `python`, `pandas`, `sqlite`, `streamlit`, `data-analysis`, `data-visualization`, `finance`, `portfolio-project`

Commands:

```bash
git init
git add .
git commit -m "Initial expense tracker project"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/personal-expense-tracker-visualization.git
git push -u origin main
```

## 11. Proof Building Strategy

Day 1: setup
- Commit: `Set up project structure`
- Screenshot: project folder

Day 2: dataset creation
- Commit: `Add synthetic expense data generator`
- Screenshot: CSV preview

Day 3: cleaning and analysis
- Commit: `Add expense cleaning and analysis modules`
- Screenshot: terminal output

Day 4: category visualization
- Commit: `Add category spending visualization`
- Screenshot: category chart

Day 5: monthly visualization
- Commit: `Add monthly and daily trend charts`
- Screenshot: monthly chart and daily trend

Day 6: reporting and dashboard
- Commit: `Add reports, Streamlit dashboard, and README`
- Screenshot: dashboard and GitHub README preview

## 12. Screenshots and Outputs

Capture:
- project folder screenshot
- expense dataset preview
- terminal output
- category-wise bar chart
- monthly spending line chart
- payment method pie chart
- daily spending trend chart
- summary report
- GitHub repository preview

## 13. Interview Preparation

1. Explain your project.
Answer: I built a Python-based personal expense tracker that reads expense data from CSV or synthetic records, cleans it, stores it in SQLite, analyzes spending patterns, creates visual charts, and exports reports. It also includes a Streamlit dashboard for interactive filtering.

2. What problem does this project solve?
Answer: It solves poor visibility into personal spending by showing where money is spent, how spending changes monthly, and which categories need better control.

3. What technologies did you use?
Answer: Python, Pandas, NumPy, SQLite, Matplotlib, Seaborn, Plotly, Streamlit, CSV, and Excel export.

4. What type of data did you use?
Answer: I used synthetic and CSV-based transaction data with date, category, amount, payment method, description, and notes.

5. How did you clean the data?
Answer: I normalized column names, converted dates, converted amounts to numeric values, removed invalid rows, standardized payment methods, and auto-filled missing categories using rules.

6. What analysis did you perform?
Answer: I calculated total income, total spending, net savings, average daily spend, category totals, monthly trends, and payment method distribution.

7. What visualizations did you create?
Answer: Category-wise bar chart, monthly spending line chart, payment method pie chart, and daily spending trend chart.

8. Why did you use SQLite?
Answer: SQLite is lightweight, file-based, easy to set up, and suitable for student projects while still demonstrating database design.

9. How can this project be improved?
Answer: It can add budget alerts, recurring expenses, OCR receipt scanning, ML-based categorization, multi-currency support, and email reports.

10. Explain it to a non-technical person.
Answer: It is like a smart notebook for money. You enter expenses, and it automatically shows charts that explain where your money is going and where you can save.

HR explanation: This project shows that I can build a complete solution, document it, test it with sample data, and present insights clearly.

Technical explanation: It demonstrates CSV ingestion, data cleaning, SQLite persistence, rule-based feature engineering, grouped analytics, chart generation, Streamlit UI, and report exports.
