# ==========================================
# FINOPSFLOW - DAY 2
# AWS BILLING DATA COLLECTION
# ==========================================

import pandas as pd
from pathlib import Path

print("=" * 45)
print(" FINOPSFLOW - DAY 2")
print(" AWS BILLING DATA COLLECTION")
print("=" * 45)

# Step 1: Set project folders
BASE_DIR = Path(__file__).resolve().parents[1]

RAW_DIR = BASE_DIR / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

# Step 2: Create sample AWS billing data
aws_data = {
    "lineItem/ProductCode": [
        "AmazonEC2",
        "AmazonS3",
        "AmazonRDS",
        "AWSLambda",
        "AmazonEC2"
    ],

    "lineItem/UnblendedCost": [
        120.50,
        45.00,
        85.75,
        12.25,
        95.00
    ],

    "lineItem/UsageType": [
        "EC2-Compute",
        "S3-Storage",
        "RDS-Database",
        "Lambda-Requests",
        "EC2-Compute"
    ],

    "product/region": [
        "ap-south-1",
        "ap-south-1",
        "ap-south-1",
        "ap-south-1",
        "us-east-1"
    ]
}

# Step 3: Convert data into DataFrame
df = pd.DataFrame(aws_data)

# Step 4: Save data as CSV
csv_path = RAW_DIR / "aws_cur_mock.csv"

df.to_csv(csv_path, index=False)

print("\nAWS billing CSV created successfully!")

# Step 5: Read AWS billing CSV
aws_df = pd.read_csv(csv_path)

print("\nAWS BILLING DATA:")
print(aws_df)

# Step 6: Display total records
print("\nTotal AWS Records:", len(aws_df))

# Step 7: Calculate total cost
total_cost = aws_df["lineItem/UnblendedCost"].sum()

print("Total AWS Cost: $", round(total_cost, 2))

# Step 8: Service-wise cost
print("\nSERVICE-WISE AWS COST:")

summary = aws_df.groupby(
    "lineItem/ProductCode"
)["lineItem/UnblendedCost"].sum()

print(summary)

print("\n" + "=" * 45)
print("DAY 2 AWS DATA COLLECTION COMPLETED!")
print("=" * 45)