
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"

orders = pd.read_csv(RAW_DIR / "olist_orders_dataset.csv")

print("=" * 65)
print("              ORDER DATA INVESTIGATION")
print("=" * 65)

print("\n1. ORDER STATUS COUNTS")
print(orders["order_status"].value_counts())

print("\n2. MISSING VALUES BY COLUMN")
print(orders.isnull().sum())

print("\n3. ORDER STATUS WITH MISSING DELIVERY DATE")

print(
    orders.groupby("order_status")[
        "order_delivered_customer_date"
    ].apply(lambda x: x.isnull().sum())
)

print("\n4. ORDER STATUS WITH MISSING CARRIER DATE")

print(
    orders.groupby("order_status")[
        "order_delivered_carrier_date"
    ].apply(lambda x: x.isnull().sum())
)

print("\n5. SAMPLE ORDERS WITH MISSING DELIVERY DATE")

missing_orders = orders[
    orders["order_delivered_customer_date"].isnull()
]

print(
    missing_orders[
        ["order_id", "order_status", "order_purchase_timestamp"]
    ].head(10)
)

print("\n" + "=" * 65)
print("          INVESTIGATION COMPLETED")
print("=" * 65)
