from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
DB_DIR = PROJECT_ROOT / "db"
OUTPUTS_DIR = PROJECT_ROOT / "outputs"
IMAGES_DIR = PROJECT_ROOT / "images"
REPORTS_DIR = PROJECT_ROOT / "reports"
DOCS_DIR = PROJECT_ROOT / "docs"

DB_PATH = DB_DIR / "expense_tracker_app.sqlite3"
SAMPLE_CSV_PATH = DATA_DIR / "synthetic_expenses.csv"


def ensure_directories() -> None:
    for directory in [DATA_DIR, DB_DIR, OUTPUTS_DIR, IMAGES_DIR, REPORTS_DIR, DOCS_DIR]:
        directory.mkdir(parents=True, exist_ok=True)
