# ==========================================
# FINOPSFLOW - DAY 6
# DUCKDB DATABASE SETUP
# ==========================================

import duckdb
from pathlib import Path

print("=" * 50)
print(" FINOPSFLOW - DAY 6")
print(" DUCKDB DATABASE SETUP")
print("=" * 50)

# Step 1: Find project folders
BASE_DIR = Path(__file__).resolve().parents[1]

PARQUET_DIR = BASE_DIR / "data" / "parquet"
DATA_DIR = BASE_DIR / "data"

# Step 2: Database location
DB_PATH = DATA_DIR / "finopsflow.duckdb"

# Step 3: Parquet files
AWS_FILE = PARQUET_DIR / "aws_cur_mock.parquet"
AZURE_FILE = PARQUET_DIR / "azure_billing_mock.parquet"

# Step 4: Check input files
if not AWS_FILE.exists() or not AZURE_FILE.exists():
    raise FileNotFoundError(
        "Parquet files are missing. Complete Day 5 first."
    )

# Step 5: Connect to DuckDB database
connection = duckdb.connect(str(DB_PATH))

print("\nDatabase created successfully!")
print("Database location:", DB_PATH)

# Step 6: Load AWS data
aws_path = AWS_FILE.as_posix().replace("'", "''")

connection.execute(f"""
    CREATE OR REPLACE TABLE aws_billing AS
    SELECT *
    FROM read_parquet('{aws_path}')
""")

print("\nAWS billing data loaded successfully!")

# Step 7: Load Azure data
azure_path = AZURE_FILE.as_posix().replace("'", "''")

connection.execute(f"""
    CREATE OR REPLACE TABLE azure_billing AS
    SELECT *
    FROM read_parquet('{azure_path}')
""")

print("Azure billing data loaded successfully!")

# Step 8: Check AWS records
print("\nAWS BILLING RECORDS")

aws_records = connection.execute("""
    SELECT * FROM aws_billing
""").fetchdf()

print(aws_records)
print("Total AWS Records:", len(aws_records))

# Step 9: Check Azure records
print("\nAZURE BILLING RECORDS")

azure_records = connection.execute("""
    SELECT * FROM azure_billing
""").fetchdf()

print(azure_records)
print("Total Azure Records:", len(azure_records))

# Step 10: Calculate AWS total cost
aws_total = connection.execute("""
    SELECT SUM("lineItem/UnblendedCost")
    FROM aws_billing
""").fetchone()[0]

# Step 11: Calculate Azure total cost
azure_total = connection.execute("""
    SELECT SUM(pretaxCost)
    FROM azure_billing
""").fetchone()[0]

print("\nCLOUD COST SUMMARY")
print("AWS Total Cost: $", round(aws_total, 2))
print("Azure Total Cost: $", round(azure_total, 2))

# Step 12: List database tables
print("\nDATABASE TABLES")

tables = connection.execute("""
    SHOW TABLES
""").fetchdf()

print(tables)

connection.close()

print("\n" + "=" * 50)
print("DAY 6 COMPLETED SUCCESSFULLY!")
print("=" * 50)