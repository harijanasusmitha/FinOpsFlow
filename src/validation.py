# ==========================================
# FINOPSFLOW - DAY 4
# DATA INSPECTION AND VALIDATION
# ==========================================

import pandas as pd
from pathlib import Path

print("=" * 50)
print(" FINOPSFLOW - DAY 4")
print(" DATA INSPECTION AND VALIDATION")
print("=" * 50)

# Step 1: Project folder
BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

# Step 2: Read AWS and Azure datasets
aws = pd.read_csv(RAW_DIR / "aws_cur_mock.csv")
azure = pd.read_csv(RAW_DIR / "azure_billing_mock.csv")

# Step 3: Inspect AWS data
print("\n1. AWS DATA INFORMATION")
print(aws.info())

print("\nAWS FIRST FIVE RECORDS")
print(aws.head())

# Step 4: Inspect Azure data
print("\n2. AZURE DATA INFORMATION")
print(azure.info())

print("\nAZURE FIRST FIVE RECORDS")
print(azure.head())

# Step 5: Check missing values
print("\n3. MISSING VALUES")

print("\nAWS Missing Values:")
print(aws.isnull().sum())

print("\nAzure Missing Values:")
print(azure.isnull().sum())

# Step 6: Check duplicates
print("\n4. DUPLICATE RECORDS")

print("AWS Duplicates:", aws.duplicated().sum())
print("Azure Duplicates:", azure.duplicated().sum())

# Step 7: Validate costs
print("\n5. COST VALIDATION")

aws_cost = pd.to_numeric(
    aws["lineItem/UnblendedCost"],
    errors="coerce"
)

azure_cost = pd.to_numeric(
    azure["pretaxCost"],
    errors="coerce"
)

print("Invalid AWS Costs:", (aws_cost.isna() | (aws_cost < 0)).sum())
print("Invalid Azure Costs:", (azure_cost.isna() | (azure_cost < 0)).sum())

# Step 8: Check data types
print("\n6. DATA TYPES")

print("\nAWS:")
print(aws.dtypes)

print("\nAzure:")
print(azure.dtypes)

# Step 9: Create validation summary
summary = pd.DataFrame({
    "Dataset": ["AWS", "Azure"],
    "Total Records": [len(aws), len(azure)],
    "Missing Values": [
        aws.isnull().sum().sum(),
        azure.isnull().sum().sum()
    ],
    "Duplicate Records": [
        aws.duplicated().sum(),
        azure.duplicated().sum()
    ],
    "Invalid Costs": [
        (aws_cost.isna() | (aws_cost < 0)).sum(),
        (azure_cost.isna() | (azure_cost < 0)).sum()
    ]
})

print("\n7. FINAL DATA QUALITY REPORT")
print(summary.to_string(index=False))

# Step 10: Save report
report_path = REPORT_DIR / "data_quality_report.csv"
summary.to_csv(report_path, index=False)

print("\nReport saved successfully!")
print("Location:", report_path)

print("\n" + "=" * 50)
print("DAY 4 VALIDATION COMPLETED!")
print("=" * 50)