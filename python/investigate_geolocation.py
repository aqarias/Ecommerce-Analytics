
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"

geo = pd.read_csv(
    RAW_DIR / "olist_geolocation_dataset.csv"
)

print("=" * 65)
print("          GEOLOCATION DATA INVESTIGATION")
print("=" * 65)

print("\n1. ORIGINAL DATA")
print("Total rows:", len(geo))

print("\n2. EXACT DUPLICATE ROWS")
print(geo.duplicated().sum())

print("\n3. UNIQUE ZIP CODE PREFIXES")
print(geo["geolocation_zip_code_prefix"].nunique())

print("\n4. DUPLICATES BY ZIP CODE PREFIX")

print(
    geo.groupby("geolocation_zip_code_prefix")
    .size()
    .sort_values(ascending=False)
    .head(10)
)

print("\n5. SAMPLE DUPLICATE ROWS")

duplicates = geo[
    geo.duplicated(keep=False)
]

print(duplicates.head(10))

print("\n6. ROWS AFTER REMOVING EXACT DUPLICATES")

geo_cleaned = geo.drop_duplicates()

print("Remaining rows:", len(geo_cleaned))
print("Removed rows:", len(geo) - len(geo_cleaned))

print("\n" + "=" * 65)
print("       GEOLOCATION INVESTIGATION COMPLETED")
print("=" * 65)
