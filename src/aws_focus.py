# ==========================================
# FINOPSFLOW - WEEK 2 DAY 2
# AWS FOCUS STANDARDIZATION
# ==========================================

import pandas as pd
import duckdb
from pathlib import Path

print("=" * 50)
print("FINOPSFLOW - AWS FOCUS STANDARDIZATION")
print("=" * 50)

# Step 1: Project paths
BASE_DIR = Path(__file__).resolve().parents[1]

RAW_DIR = BASE_DIR / "data" / "raw"
OUTPUT_DIR = BASE_DIR / "data" / "standardized"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

INPUT_FILE = RAW_DIR / "aws_cur_mock.csv"
OUTPUT_FILE = OUTPUT_DIR / "aws_focus.parquet"

# Step 2: Check input file
if not INPUT_FILE.exists():
    raise FileNotFoundError(
        f"AWS CSV file not found: {INPUT_FILE}"
    )

# Step 3: Read AWS billing data
aws = pd.read_csv(INPUT_FILE)

print("\nOriginal AWS data:")
print(aws.head())

# Step 4: Create standardized data
focus = pd.DataFrame()

focus["ServiceProviderName"] = "AWS"

focus["ServiceName"] = aws["lineItem/ProductCode"]

focus["ServiceCategory"] = (
    focus["ServiceName"]
    .map({
        "AmazonEC2": "Compute",
        "AmazonS3": "Storage",
        "AmazonRDS": "Database",
        "AWSLambda": "Compute"
    })
    .fillna("Other")
)

focus["BilledCost"] = pd.to_numeric(
    aws["lineItem/UnblendedCost"],
    errors="coerce"
)

focus["BillingCurrency"] = "USD"

focus["RegionName"] = aws["product/region"]

# These fields are unavailable in our mock AWS source.
focus["ChargePeriodStart"] = pd.NaT
focus["ChargePeriodEnd"] = pd.NaT
focus["ResourceName"] = pd.NA

# Step 5: Check costs
if focus["BilledCost"].isna().any():
    raise ValueError("Invalid AWS cost values found.")

if (focus["BilledCost"] < 0).any():
    raise ValueError("Negative AWS cost values found.")

# Step 6: Save using DuckDB
connection = duckdb.connect()

connection.register("aws_focus_data", focus)

output_path = OUTPUT_FILE.as_posix().replace("'", "''")

connection.execute(f"""
    COPY aws_focus_data
    TO '{output_path}'
    (FORMAT PARQUET)
""")

# Step 7: Read and verify output
result = connection.execute(f"""
    SELECT *
    FROM read_parquet('{output_path}')
""").fetchdf()

print("\nStandardized AWS FOCUS data:")
print(result)

print("\nTotal AWS records:", len(result))
print(
    "Total AWS billed cost: $",
    round(result["BilledCost"].sum(), 2)
)

connection.close()

print("\nOutput saved:", OUTPUT_FILE)
print("\nAWS FOCUS STANDARDIZATION COMPLETED!")