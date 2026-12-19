
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
CLEAN_DIR = BASE_DIR / "data" / "cleaned"

print("=" * 65)
print("             CLEANED DATA VERIFICATION")
print("=" * 65)

csv_files = list(CLEAN_DIR.glob("*.csv"))

print("\nTotal cleaned CSV files:", len(csv_files))

for file in csv_files:

    df = pd.read_csv(file)

    print("\nDataset:", file.name)
    print("Rows:", len(df))
    print("Columns:", len(df.columns))
    print("Missing values:", df.isnull().sum().sum())
    print("Duplicate rows:", df.duplicated().sum())

print("\n" + "=" * 65)
print("          VERIFICATION COMPLETED")
print("=" * 65)
