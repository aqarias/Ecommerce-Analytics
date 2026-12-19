
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
CLEAN_DIR = BASE_DIR / "data" / "cleaned"
REPORT_DIR = BASE_DIR / "reports"

orders = pd.read_csv(
    CLEAN_DIR / "olist_orders_dataset.csv"
)

items = pd.read_csv(
    CLEAN_DIR / "olist_order_items_dataset.csv"
)

# Merge orders and order items
sales = pd.merge(
    items,
    orders[["order_id", "order_status", "order_purchase_timestamp"]],
    on="order_id",
    how="left"
)

# Calculate revenue
total_revenue = sales["price"].sum()

delivered_sales = sales[
    sales["order_status"] == "delivered"
]

delivered_revenue = delivered_sales["price"].sum()

total_orders = orders["order_id"].nunique()

delivered_orders = orders[
    orders["order_status"] == "delivered"
]["order_id"].nunique()

average_order_value = total_revenue / total_orders

delivered_aov = (
    delivered_revenue / delivered_orders
)

print("=" * 65)
print("                 E-COMMERCE SALES ANALYSIS")
print("=" * 65)

print("\n1. OVERALL SALES")
print("Total Orders:", total_orders)
print("Total Order Items:", len(items))
print(f"Total Item Revenue: R$ {total_revenue:,.2f}")
print(f"Average Order Value: R$ {average_order_value:,.2f}")

print("\n2. DELIVERED SALES")
print("Delivered Orders:", delivered_orders)
print("Delivered Order Items:", len(delivered_sales))
print(f"Delivered Item Revenue: R$ {delivered_revenue:,.2f}")
print(f"Delivered Average Order Value: R$ {delivered_aov:,.2f}")

print("\n3. SALES BY ORDER STATUS")

status_sales = (
    sales.groupby("order_status")["price"]
    .sum()
    .sort_values(ascending=False)
)

print(status_sales)

# Save report
REPORT_DIR.mkdir(parents=True, exist_ok=True)

status_sales.to_csv(
    REPORT_DIR / "sales_by_order_status.csv",
    header=["Revenue"]
)

print("\nReport saved:")
print(REPORT_DIR / "sales_by_order_status.csv")

print("\n" + "=" * 65)
print("              SALES ANALYSIS COMPLETED")
print("=" * 65)
