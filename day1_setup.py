import os
import sys
import importlib
from pathlib import Path

print("=" * 45)
print("       FINOPSFLOW - DAY 1")
print("       PROJECT SETUP")
print("=" * 45)

# 1. Check Python version
print("\n1. Python Version:")
print(sys.version)

# 2. Create project folders
print("\n2. Creating Project Folders:")

folders = [
    "data/raw",
    "data/parquet",
    "src",
    "reports",
    "documentation"
]

for folder in folders:
    Path(folder).mkdir(parents=True, exist_ok=True)
    print(folder, "- Created")

# 3. Check libraries
print("\n3. Checking Libraries:")

libraries = ["pandas", "pyarrow", "duckdb"]

for library in libraries:
    try:
        module = importlib.import_module(library)
        print(library, "- Installed")
    except ImportError:
        print(library, "- Not Installed")

# 4. Display project location
print("\n4. Project Location:")
print(os.getcwd())

# 5. Completion message
print("\n" + "=" * 45)
print("FINOPSFLOW DAY 1 COMPLETED!")
print("=" * 45)
print("Next: Day 2 - AWS Billing Data Collection")