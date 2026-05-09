from src.analyze import calculate_kpis, fetch_transactions
from src.config import SAMPLE_CSV_PATH
from src.data_generator import create_synthetic_expenses
from src.ingest import clean_expense_data, load_expense_csv, upsert_transactions
from src.models import init_db
from src.report import export_analysis_tables, export_excel_report, generate_text_report
from src.visualize import save_all_charts


def run_pipeline() -> None:
    print("Starting Personal Expense Tracker pipeline...")

    init_db()
    generated_df = create_synthetic_expenses(SAMPLE_CSV_PATH)
    print(f"Created synthetic dataset: {SAMPLE_CSV_PATH} ({len(generated_df)} rows)")

    raw_df = load_expense_csv(SAMPLE_CSV_PATH)
    clean_df = clean_expense_data(raw_df)
    inserted = upsert_transactions(clean_df, raw_source=str(SAMPLE_CSV_PATH))
    print(f"Loaded and cleaned transactions. New rows inserted into SQLite: {inserted}")

    transactions = fetch_transactions()
    kpis = calculate_kpis(transactions)
    print("\nKey Insights")
    print("-" * 40)
    print(f"Total income: Rs. {kpis['total_income']:,.2f}")
    print(f"Total spending: Rs. {kpis['total_spent']:,.2f}")
    print(f"Net savings: Rs. {kpis['net_savings']:,.2f}")
    print(f"Highest spending category: {kpis['highest_spending_category']}")
    print(f"Average daily spending: Rs. {kpis['average_daily_spend']:,.2f}")

    chart_paths = save_all_charts(transactions)
    table_paths = export_analysis_tables(transactions)
    text_report = generate_text_report(transactions)
    excel_report = export_excel_report(transactions)

    print("\nGenerated chart images:")
    for path in chart_paths:
        print(f"- {path}")

    print("\nGenerated output tables:")
    for path in table_paths.values():
        print(f"- {path}")

    print("\nGenerated reports:")
    print(f"- {text_report}")
    print(f"- {excel_report}")
    print("\nPipeline completed successfully.")


if __name__ == "__main__":
    run_pipeline()
