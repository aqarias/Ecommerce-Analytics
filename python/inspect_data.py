
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"

csv_files = list(RAW_DIR.glob("*.csv"))

print("=" * 65)
print("          E-COMMERCE DATASET INSPECTION")
print("=" * 65)

print(f"\nTotal CSV files found: {len(csv_files)}")

for file in csv_files:
    print("\n" + "-" * 65)
    print(f"FILE: {file.name}")

    df = pd.read_csv(file)

    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nFirst 3 records:")
    print(df.head(3).to_string(index=False))

    print("\nMissing values:")
    print(df.isnull().sum().to_string())

print("\n" + "=" * 65)
print("          DATASET INSPECTION COMPLETED")
print("=" * 65)
