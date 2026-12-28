# ==========================================
# FINOPSFLOW - WEEK 2 DAY 3
# AZURE FOCUS STANDARDIZATION
# ==========================================

import pandas as pd
import duckdb
from pathlib import Path

print("=" * 50)
print("FINOPSFLOW - AZURE FOCUS STANDARDIZATION")
print("=" * 50)

# Step 1: Project paths
BASE_DIR = Path(__file__).resolve().parents[1]

RAW_DIR = BASE_DIR / "data" / "raw"
OUTPUT_DIR = BASE_DIR / "data" / "standardized"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

INPUT_FILE = RAW_DIR / "azure_billing_mock.csv"
OUTPUT_FILE = OUTPUT_DIR / "azure_focus.parquet"

# Step 2: Check input file
if not INPUT_FILE.exists():
    raise FileNotFoundError(
        f"Azure CSV file not found: {INPUT_FILE}"
    )

# Step 3: Read Azure billing data
azure = pd.read_csv(INPUT_FILE)

print("\nOriginal Azure data:")
print(azure.head())

# Step 4: Create standardized data
focus = pd.DataFrame()

focus["ServiceProviderName"] = "Azure"

focus["ServiceName"] = azure["meterCategory"]

focus["ServiceCategory"] = (
    focus["ServiceName"]
    .map({
        "Virtual Machines": "Compute",
        "Storage": "Storage",
        "SQL Database": "Database",
        "Azure Functions": "Compute"
    })
    .fillna("Other")
)

focus["BilledCost"] = pd.to_numeric(
    azure["pretaxCost"],
    errors="coerce"
)

focus["BillingCurrency"] = azure["currency"]

focus["ChargePeriodStart"] = pd.to_datetime(
    azure["date"],
    errors="coerce"
)

# End date is unavailable in the mock dataset.
focus["ChargePeriodEnd"] = pd.NaT

focus["RegionName"] = azure["resourceLocation"]

focus["ResourceName"] = azure["resourceName"]

# Step 5: Validate data
if focus["BilledCost"].isna().any():
    raise ValueError("Invalid Azure cost values found.")

if (focus["BilledCost"] < 0).any():
    raise ValueError("Negative Azure cost values found.")

if focus["BillingCurrency"].isna().any():
    raise ValueError("Missing Azure currency values found.")

# Step 6: Save using DuckDB
connection = duckdb.connect()

connection.register("azure_focus_data", focus)

output_path = OUTPUT_FILE.as_posix().replace("'", "''")

connection.execute(f"""
    COPY azure_focus_data
    TO '{output_path}'
    (FORMAT PARQUET)
""")

# Step 7: Read and verify output
result = connection.execute(f"""
    SELECT *
    FROM read_parquet('{output_path}')
""").fetchdf()

print("\nStandardized Azure FOCUS data:")
print(result)

print("\nTotal Azure records:", len(result))

print(
    "Total Azure billed cost: $",
    round(result["BilledCost"].sum(), 2)
)

connection.close()

print("\nOutput saved:", OUTPUT_FILE)
print("\nAZURE FOCUS STANDARDIZATION COMPLETED!")