
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"

products = pd.read_csv(
    RAW_DIR / "olist_products_dataset.csv"
)

print("=" * 65)
print("             PRODUCT DATA INVESTIGATION")
print("=" * 65)

print("\n1. MISSING VALUES BY COLUMN")
print(products.isnull().sum())

print("\n2. TOTAL MISSING VALUES")
print(products.isnull().sum().sum())

print("\n3. PRODUCTS WITH MISSING CATEGORY")

missing_category = products[
    products["product_category_name"].isnull()
]

print("Total:", len(missing_category))
print(missing_category.head(5))

print("\n4. PRODUCTS WITH MISSING DIMENSIONS OR WEIGHT")

missing_dimensions = products[
    products[
        [
            "product_weight_g",
            "product_length_cm",
            "product_height_cm",
            "product_width_cm"
        ]
    ].isnull().any(axis=1)
]

print("Total:", len(missing_dimensions))
print(missing_dimensions.head(5))

print("\n5. PRODUCT CATEGORY COUNTS")
print(
    products["product_category_name"]
    .value_counts()
    .head(10)
)

print("\n" + "=" * 65)
print("         PRODUCT INVESTIGATION COMPLETED")
print("=" * 65)
