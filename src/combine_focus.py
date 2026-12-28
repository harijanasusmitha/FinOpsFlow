# ==========================================
# FINOPSFLOW - WEEK 2 DAY 4
# COMBINE AND VALIDATE FOCUS DATA
# ==========================================

import duckdb
from pathlib import Path

print("=" * 55)
print("FINOPSFLOW - COMBINE AWS AND AZURE FOCUS DATA")
print("=" * 55)

# Step 1: Project paths
BASE_DIR = Path(__file__).resolve().parents[1]

INPUT_DIR = BASE_DIR / "data" / "standardized"
OUTPUT_DIR = BASE_DIR / "data" / "standardized"

AWS_FILE = INPUT_DIR / "aws_focus.parquet"
AZURE_FILE = INPUT_DIR / "azure_focus.parquet"

OUTPUT_FILE = OUTPUT_DIR / "unified_focus.parquet"

# Step 2: Check input files
if not AWS_FILE.exists():
    raise FileNotFoundError("AWS FOCUS file is missing!")

if not AZURE_FILE.exists():
    raise FileNotFoundError("Azure FOCUS file is missing!")

print("\nBoth input files found!")

# Step 3: Connect to DuckDB
connection = duckdb.connect()

aws_path = AWS_FILE.as_posix().replace("'", "''")
azure_path = AZURE_FILE.as_posix().replace("'", "''")
output_path = OUTPUT_FILE.as_posix().replace("'", "''")

# Step 4: Combine AWS and Azure data
connection.execute(f"""
    CREATE TABLE unified_focus AS

    SELECT * FROM read_parquet('{aws_path}')

    UNION ALL

    SELECT * FROM read_parquet('{azure_path}')
""")

print("\nAWS and Azure data combined!")

# Step 5: Check total records
total_records = connection.execute("""
    SELECT COUNT(*)
    FROM unified_focus
""").fetchone()[0]

print("Total Records:", total_records)

# Step 6: Provider-wise records
print("\nPROVIDER SUMMARY")

provider_summary = connection.execute("""
    SELECT
        ServiceProviderName,
        COUNT(*) AS TotalRecords,
        ROUND(SUM(BilledCost), 2) AS TotalCost
    FROM unified_focus
    GROUP BY ServiceProviderName
    ORDER BY ServiceProviderName
""").fetchdf()

print(provider_summary.to_string(index=False))

# Step 7: Check missing values
print("\nMISSING VALUE CHECK")

missing = connection.execute("""
    SELECT
        COUNT(*) FILTER (
            WHERE ServiceProviderName IS NULL
        ) AS MissingProvider,

        COUNT(*) FILTER (
            WHERE ServiceName IS NULL
        ) AS MissingService,

        COUNT(*) FILTER (
            WHERE BilledCost IS NULL
        ) AS MissingCost,

        COUNT(*) FILTER (
            WHERE BillingCurrency IS NULL
        ) AS MissingCurrency

    FROM unified_focus
""").fetchdf()

print(missing.to_string(index=False))

# Step 8: Check invalid costs
invalid_costs = connection.execute("""
    SELECT COUNT(*)
    FROM unified_focus
    WHERE BilledCost < 0
       OR BilledCost IS NULL
""").fetchone()[0]

print("\nInvalid Costs:", invalid_costs)

# Step 9: Check duplicate records
duplicates = connection.execute("""
    SELECT COUNT(*)
    FROM (
        SELECT
            ServiceProviderName,
            ServiceName,
            BilledCost,
            BillingCurrency,
            RegionName,
            ResourceName,
            ChargePeriodStart,
            ChargePeriodEnd
        FROM unified_focus
        GROUP BY ALL
        HAVING COUNT(*) > 1
    )
""").fetchone()[0]

print("Duplicate Groups:", duplicates)

# Step 10: Save unified Parquet
connection.execute(f"""
    COPY unified_focus
    TO '{output_path}'
    (FORMAT PARQUET)
""")

print("\nUnified Parquet file saved!")

# Step 11: Verify saved file
saved_count = connection.execute(f"""
    SELECT COUNT(*)
    FROM read_parquet('{output_path}')
""").fetchone()[0]

print("Saved Records:", saved_count)

# Step 12: Final validation
if (
    total_records == 10
    and saved_count == 10
    and invalid_costs == 0
):
    print("\nALL MAIN VALIDATION CHECKS PASSED!")
else:
    print("\nPLEASE CHECK THE VALIDATION RESULTS.")

print("\nOutput:", OUTPUT_FILE)

connection.close()

print("\nDAY 4 COMPLETED!")