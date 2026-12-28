# ==========================================
# FINOPSFLOW - DAY 3
# AZURE BILLING DATA COLLECTION
# ==========================================

import pandas as pd
from pathlib import Path

print("=" * 45)
print(" FINOPSFLOW - DAY 3")
print(" AZURE BILLING DATA COLLECTION")
print("=" * 45)

# Step 1: Project folder location
BASE_DIR = Path(__file__).resolve().parents[1]

RAW_DIR = BASE_DIR / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

# Step 2: Create sample Azure billing data
azure_data = {
    "date": [
        "2026-12-01",
        "2026-12-02",
        "2026-12-03",
        "2026-12-04",
        "2026-12-05"
    ],

    "meterCategory": [
        "Virtual Machines",
        "Storage",
        "SQL Database",
        "Azure Functions",
        "Virtual Machines"
    ],

    "resourceName": [
        "VM-Server-01",
        "Storage-Account-01",
        "SQL-Database-01",
        "Function-App-01",
        "VM-Server-02"
    ],

    "pretaxCost": [
        150.50,
        40.00,
        90.75,
        15.25,
        110.00
    ],

    "currency": [
        "USD",
        "USD",
        "USD",
        "USD",
        "USD"
    ],

    "resourceLocation": [
        "Central India",
        "Central India",
        "East US",
        "Central India",
        "East US"
    ]
}

# Step 3: Convert data into DataFrame
df = pd.DataFrame(azure_data)

# Step 4: Save as CSV
csv_path = RAW_DIR / "azure_billing_mock.csv"

df.to_csv(csv_path, index=False)

print("\nAzure billing CSV created successfully!")

# Step 5: Read CSV file
azure_df = pd.read_csv(csv_path)

print("\nAZURE BILLING DATA:")
print(azure_df.to_string(index=False))

# Step 6: Total records
print("\nTotal Azure Records:", len(azure_df))

# Step 7: Calculate total cost
total_cost = azure_df["pretaxCost"].sum()

print("Total Azure Cost: $", round(total_cost, 2))

# Step 8: Service-wise cost
print("\nSERVICE-WISE AZURE COST:")

summary = azure_df.groupby(
    "meterCategory"
)["pretaxCost"].sum()

print(summary)

# Step 9: Completion message
print("\n" + "=" * 45)
print("DAY 3 AZURE DATA COLLECTION COMPLETED!")
print("=" * 45)