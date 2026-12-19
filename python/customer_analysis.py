
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
CLEAN_DIR = BASE_DIR / "data" / "cleaned"
REPORT_DIR = BASE_DIR / "reports"

customers = pd.read_csv(
    CLEAN_DIR / "olist_customers_dataset.csv"
)

orders = pd.read_csv(
    CLEAN_DIR / "olist_orders_dataset.csv"
)

items = pd.read_csv(
    CLEAN_DIR / "olist_order_items_dataset.csv"
)

# 1. Unique customers
unique_customers = customers["customer_unique_id"].nunique()

# 2. Customers by city
city_customers = (
    customers.groupby("customer_city")["customer_unique_id"]
    .nunique()
    .sort_values(ascending=False)
    .head(10)
)

# 3. Merge customer, order and item data
customer_orders = pd.merge(
    orders[["order_id", "customer_id", "order_status"]],
    customers[["customer_id", "customer_state"]],
    on="customer_id",
    how="left"
)

sales = pd.merge(
    items[["order_id", "price"]],
    customer_orders,
    on="order_id",
    how="left"
)

# Keep delivered orders
sales = sales[
    sales["order_status"] == "delivered"
]

# Revenue by state
state_revenue = (
    sales.groupby("customer_state")["price"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("=" * 65)
print("              CUSTOMER & CITY ANALYSIS")
print("=" * 65)

print("\n1. TOTAL UNIQUE CUSTOMERS")
print(unique_customers)

print("\n2. TOP 10 CITIES BY CUSTOMER COUNT")
print(city_customers.to_string())

print("\n3. TOP 10 STATES BY DELIVERED REVENUE")
print(state_revenue.to_string())

# Save reports
REPORT_DIR.mkdir(parents=True, exist_ok=True)

city_customers.to_csv(
    REPORT_DIR / "top_10_customer_cities.csv",
    header=["Customers"]
)

state_revenue.to_csv(
    REPORT_DIR / "top_10_state_revenue.csv",
    header=["Revenue"]
)

print("\nReports saved successfully.")

print("\n" + "=" * 65)
print("          CUSTOMER ANALYSIS COMPLETED")
print("=" * 65)
