
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
CLEAN_DIR = BASE_DIR / "data" / "cleaned"
REPORT_DIR = BASE_DIR / "reports"

CLEAN_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

cleaning_results = []

print("=" * 65)
print("              DATA CLEANING PIPELINE")
print("=" * 65)

for file in RAW_DIR.glob("*.csv"):

    print(f"\nProcessing: {file.name}")

    df = pd.read_csv(file)

    original_rows = len(df)
    original_missing = df.isnull().sum().sum()
    original_duplicates = df.duplicated().sum()

    # 1. Clean geolocation dataset
    if file.name == "olist_geolocation_dataset.csv":
        df = df.drop_duplicates()

    # 2. Clean products dataset
    elif file.name == "olist_products_dataset.csv":
        df["product_category_name"] = (
            df["product_category_name"].fillna("Unknown")
        )

    # Other datasets:
    # Keep missing values because they may be meaningful.

    cleaned_rows = len(df)
    cleaned_missing = df.isnull().sum().sum()
    cleaned_duplicates = df.duplicated().sum()

    output_file = CLEAN_DIR / file.name
    df.to_csv(output_file, index=False)

    cleaning_results.append({
        "Dataset": file.name,
        "Original_Rows": original_rows,
        "Cleaned_Rows": cleaned_rows,
        "Rows_Removed": original_rows - cleaned_rows,
        "Original_Missing_Values": original_missing,
        "Cleaned_Missing_Values": cleaned_missing,
        "Original_Duplicates": original_duplicates,
        "Remaining_Duplicates": cleaned_duplicates
    })

    print("Original rows:", original_rows)
    print("Cleaned rows:", cleaned_rows)
    print("Rows removed:", original_rows - cleaned_rows)
    print("Remaining missing values:", cleaned_missing)
    print("Remaining duplicates:", cleaned_duplicates)

# Save cleaning summary
summary_df = pd.DataFrame(cleaning_results)

summary_path = REPORT_DIR / "data_cleaning_summary.csv"

summary_df.to_csv(summary_path, index=False)

print("\n" + "=" * 65)
print("           DATA CLEANING COMPLETED")
print("=" * 65)

print("\nCleaned datasets saved in:")
print(CLEAN_DIR)

print("\nCleaning report saved at:")
print(summary_path)
