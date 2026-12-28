# ==========================================
# FINOPSFLOW - DAY 5
# CSV TO PARQUET USING DUCKDB
# ==========================================

import duckdb
from pathlib import Path

print("=" * 50)
print(" FINOPSFLOW - DAY 5")
print(" CSV TO PARQUET CONVERSION")
print("=" * 50)

# Step 1: Project folders
BASE_DIR = Path(__file__).resolve().parents[1]

RAW_DIR = BASE_DIR / "data" / "raw"
PARQUET_DIR = BASE_DIR / "data" / "parquet"

PARQUET_DIR.mkdir(parents=True, exist_ok=True)

# Step 2: Connect to DuckDB
connection = duckdb.connect()

# Step 3: Convert AWS CSV
aws_csv = (RAW_DIR / "aws_cur_mock.csv").as_posix()
aws_parquet = (PARQUET_DIR / "aws_cur_mock.parquet").as_posix()

connection.execute(
    f"COPY (SELECT * FROM read_csv_auto('{aws_csv}')) "
    f"TO '{aws_parquet}' (FORMAT PARQUET)"
)

print("\nAWS CSV converted successfully!")

# Step 4: Convert Azure CSV
azure_csv = (RAW_DIR / "azure_billing_mock.csv").as_posix()
azure_parquet = (PARQUET_DIR / "azure_billing_mock.parquet").as_posix()

connection.execute(
    f"COPY (SELECT * FROM read_csv_auto('{azure_csv}')) "
    f"TO '{azure_parquet}' (FORMAT PARQUET)"
)

print("Azure CSV converted successfully!")

# Step 5: Check AWS records
aws_result = connection.execute(
    f"SELECT * FROM read_parquet('{aws_parquet}')"
).fetchdf()

# Step 6: Check Azure records
azure_result = connection.execute(
    f"SELECT * FROM read_parquet('{azure_parquet}')"
).fetchdf()

print("\nAWS Records:", len(aws_result))
print("Azure Records:", len(azure_result))

print("\nAWS Data:")
print(aws_result.head())

print("\nAzure Data:")
print(azure_result.head())

connection.close()

print("\nDAY 5 COMPLETED SUCCESSFULLY!")