import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

PARQUET_FILE = BASE_DIR / "data" / "standardized" / "unified_focus.parquet"
DB_FILE = BASE_DIR / "data" / "finopsflow.duckdb"

if not PARQUET_FILE.exists():
    print("ERROR: unified_focus.parquet not found.")
    print("Please complete Week 2 Day 4 first.")
    raise SystemExit

connection = duckdb.connect(str(DB_FILE))

connection.execute("""
    CREATE OR REPLACE TABLE unified_focus AS
    SELECT *
    FROM read_parquet(?)
""", [str(PARQUET_FILE)])

count = connection.execute("""
    SELECT COUNT(*) FROM unified_focus
""").fetchone()[0]

print("Unified FOCUS data loaded successfully!")
print("Total records:", count)

connection.close()