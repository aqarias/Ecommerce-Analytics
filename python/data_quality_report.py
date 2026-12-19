
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(exist_ok=True)

csv_files = list(RAW_DIR.glob("*.csv"))

quality_results = []

print("=" * 65)
print("              DATA QUALITY REPORT")
print("=" * 65)

for file in csv_files:

    df = pd.read_csv(file)

    total_rows = len(df)
    total_columns = len(df.columns)

    missing_values = df.isnull().sum().sum()
    duplicate_rows = df.duplicated().sum()

    print("\nDataset:", file.name)
    print("Total Rows:", total_rows)
    print("Total Columns:", total_columns)
    print("Missing Values:", missing_values)
    print("Duplicate Rows:", duplicate_rows)

    quality_results.append({
        "Dataset": file.name,
        "Total_Rows": total_rows,
        "Total_Columns": total_columns,
        "Missing_Values": missing_values,
        "Duplicate_Rows": duplicate_rows
    })

quality_df = pd.DataFrame(quality_results)

quality_df.to_csv(
    REPORT_DIR / "data_quality_report.csv",
    index=False
)

print("\n" + "=" * 65)
print("          DATA QUALITY REPORT COMPLETED")
print("=" * 65)

print("\nReport saved:")
print(REPORT_DIR / "data_quality_report.csv")
