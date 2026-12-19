
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
CLEAN_DIR = BASE_DIR / "data" / "cleaned"
REPORT_DIR = BASE_DIR / "reports"

items = pd.read_csv(
    CLEAN_DIR / "olist_order_items_dataset.csv"
)

orders = pd.read_csv(
    CLEAN_DIR / "olist_orders_dataset.csv"
)

products = pd.read_csv(
    CLEAN_DIR / "olist_products_dataset.csv"
)

translation = pd.read_csv(
    CLEAN_DIR / "product_category_name_translation.csv"
)

# Merge order status
sales = pd.merge(
    items,
    orders[["order_id", "order_status"]],
    on="order_id",
    how="left"
)

# Keep delivered orders
sales = sales[
    sales["order_status"] == "delivered"
]

# Merge product categories
sales = pd.merge(
    sales,
    products[["product_id", "product_category_name"]],
    on="product_id",
    how="left"
)

# Translate Portuguese category names into English
sales = pd.merge(
    sales,
    translation,
    on="product_category_name",
    how="left"
)

sales["product_category_name_english"] = (
    sales["product_category_name_english"].fillna("Unknown")
)

# Revenue by category
category_revenue = (
    sales.groupby("product_category_name_english")["price"]
    .sum()
    .sort_values(ascending=False)
)

top_10_categories = category_revenue.head(10)

print("=" * 65)
print("              PRODUCT CATEGORY ANALYSIS")
print("=" * 65)

print("\nTOP 10 CATEGORIES BY DELIVERED REVENUE")

print(
    top_10_categories.to_string()
)

print("\nTOTAL DELIVERED CATEGORY REVENUE")

print(f"R$ {category_revenue.sum():,.2f}")

# Save report
REPORT_DIR.mkdir(parents=True, exist_ok=True)

top_10_categories.to_csv(
    REPORT_DIR / "top_10_categories.csv",
    header=["Revenue"]
)

print("\nReport saved:")
print(REPORT_DIR / "top_10_categories.csv")

print("\n" + "=" * 65)
print("          CATEGORY ANALYSIS COMPLETED")
print("=" * 65)
