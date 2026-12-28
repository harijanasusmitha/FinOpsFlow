# ==========================================
# FINOPSFLOW - DAY 7
# WEEK 1 TESTING AND DOCUMENTATION
# ==========================================

import pandas as pd
import duckdb
from pathlib import Path

print("=" * 50)
print(" FINOPSFLOW - WEEK 1 FINAL TESTING")
print("=" * 50)

# Step 1: Project paths
BASE_DIR = Path(__file__).resolve().parents[1]

RAW_DIR = BASE_DIR / "data" / "raw"
PARQUET_DIR = BASE_DIR / "data" / "parquet"
DATA_DIR = BASE_DIR / "data"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

DB_PATH = DATA_DIR / "finopsflow.duckdb"

# Step 2: Check required files
required_files = [
    RAW_DIR / "aws_cur_mock.csv",
    RAW_DIR / "azure_billing_mock.csv",
    PARQUET_DIR / "aws_cur_mock.parquet",
    PARQUET_DIR / "azure_billing_mock.parquet",
    DB_PATH
]

print("\n1. FILE CHECKING")

all_files_exist = True

for file in required_files:
    if file.exists():
        print("PASS:", file.name)
    else:
        print("FAIL:", file.name)
        all_files_exist = False

# Step 3: Stop if required files are missing
if not all_files_exist:
    raise FileNotFoundError(
        "Some project files are missing. Check the output above."
    )

# Step 4: Read CSV files
aws_csv = pd.read_csv(RAW_DIR / "aws_cur_mock.csv")
azure_csv = pd.read_csv(RAW_DIR / "azure_billing_mock.csv")

print("\n2. CSV TESTING")
print("AWS CSV records:", len(aws_csv))
print("Azure CSV records:", len(azure_csv))

# Step 5: Read Parquet files using DuckDB

connection = duckdb.connect(str(DB_PATH))

aws_path = (
    PARQUET_DIR / "aws_cur_mock.parquet"
).as_posix().replace("'", "''")

azure_path = (
    PARQUET_DIR / "azure_billing_mock.parquet"
).as_posix().replace("'", "''")

aws_parquet = connection.execute(
    f"SELECT * FROM read_parquet('{aws_path}')"
).fetchdf()

azure_parquet = connection.execute(
    f"SELECT * FROM read_parquet('{azure_path}')"
).fetchdf()

print("\n3. PARQUET TESTING")
print("AWS Parquet records:", len(aws_parquet))
print("Azure Parquet records:", len(azure_parquet))

# Step 6: Compare CSV and Parquet records

assert len(aws_csv) == len(aws_parquet)
assert len(azure_csv) == len(azure_parquet)

print("CSV and Parquet record counts match!")
print("\n3. PARQUET TESTING")
print("AWS Parquet records:", len(aws_parquet))
print("Azure Parquet records:", len(azure_parquet))

# Step 6: Compare CSV and Parquet records
assert len(aws_csv) == len(aws_parquet)
assert len(azure_csv) == len(azure_parquet)

print("CSV and Parquet record counts match!")

# Step 7: Test DuckDB
connection = duckdb.connect(str(DB_PATH))

tables = connection.execute(
    "SHOW TABLES"
).fetchdf()["name"].tolist()

print("\n4. DATABASE TESTING")
print("Database tables:", tables)

assert "aws_billing" in tables
assert "azure_billing" in tables

aws_count = connection.execute(
    "SELECT COUNT(*) FROM aws_billing"
).fetchone()[0]

azure_count = connection.execute(
    "SELECT COUNT(*) FROM azure_billing"
).fetchone()[0]

print("AWS database records:", aws_count)
print("Azure database records:", azure_count)

assert aws_count == len(aws_csv)
assert azure_count == len(azure_csv)

# Step 8: Verify total costs
aws_total = connection.execute("""
    SELECT SUM("lineItem/UnblendedCost")
    FROM aws_billing
""").fetchone()[0]

azure_total = connection.execute("""
    SELECT SUM(pretaxCost)
    FROM azure_billing
""").fetchone()[0]

print("\n5. COST TESTING")
print("AWS Total: $", round(aws_total, 2))
print("Azure Total: $", round(azure_total, 2))

assert round(aws_total, 2) == 358.50
assert round(azure_total, 2) == 406.50

connection.close()

# Step 9: Generate Week 1 report
report = """
FINOPSFLOW - WEEK 1 PROJECT REPORT

Project: Cloud Cost Intelligence & Unit Economics Engine

WEEK 1 ACTIVITIES:

Day 1: Project Setup
Day 2: AWS Billing Data Collection
Day 3: Azure Billing Data Collection
Day 4: Data Inspection and Validation
Day 5: CSV to Parquet Conversion
Day 6: DuckDB Database Setup
Day 7: Testing and Documentation

TOOLS USED:
Python
Pandas
PyArrow
DuckDB
SQL
VS Code

DATASETS:
AWS Mock Billing Records: 5
Azure Mock Billing Records: 5

DATABASE TABLES:
aws_billing
azure_billing

CLOUD COST SUMMARY:
AWS Total Cost: $358.50
Azure Total Cost: $406.50

DATA SOURCE:
Synthetic mock training data.
Not actual customer cloud invoices.

RESULT:
Week 1 testing completed successfully.
"""

report_path = REPORT_DIR / "week1_project_report.txt"

report_path.write_text(report, encoding="utf-8")

print("\n6. DOCUMENTATION")
print("Week 1 report saved:", report_path)

print("\n" + "=" * 50)
print(" ALL WEEK 1 TESTS PASSED!")
print(" WEEK 1 COMPLETED SUCCESSFULLY!")
print("=" * 50)