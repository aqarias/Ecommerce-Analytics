
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
CLEAN_DIR = BASE_DIR / "data" / "cleaned"
REPORT_DIR = BASE_DIR / "reports"

orders = pd.read_csv(
    CLEAN_DIR / "olist_orders_dataset.csv"
)

# Keep delivered orders
delivery = orders[
    orders["order_status"] == "delivered"
].copy()

# Convert date columns
date_columns = [
    "order_purchase_timestamp",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for column in date_columns:
    delivery[column] = pd.to_datetime(delivery[column])

# Remove records with missing dates for delivery calculations
delivery = delivery.dropna(subset=date_columns)

# Calculate delivery time in days
delivery["delivery_days"] = (
    delivery["order_delivered_customer_date"]
    - delivery["order_purchase_timestamp"]
).dt.total_seconds() / 86400

# Calculate delay in days
delivery["delay_days"] = (
    delivery["order_delivered_customer_date"]
    - delivery["order_estimated_delivery_date"]
).dt.total_seconds() / 86400

# On-time and late deliveries
on_time = delivery[
    delivery["delay_days"] <= 0
]

late = delivery[
    delivery["delay_days"] > 0
]

total_deliveries = len(delivery)

on_time_percentage = (
    len(on_time) / total_deliveries
) * 100

late_percentage = (
    len(late) / total_deliveries
) * 100

average_delivery_days = delivery["delivery_days"].mean()

average_delay_days = delivery["delay_days"].mean()

print("=" * 65)
print("             DELIVERY PERFORMANCE ANALYSIS")
print("=" * 65)

print("\n1. TOTAL DELIVERED ORDERS ANALYSED")
print(total_deliveries)

print("\n2. AVERAGE DELIVERY TIME")
print(f"{average_delivery_days:.2f} days")

print("\n3. ON-TIME DELIVERIES")
print(len(on_time))

print("\n4. LATE DELIVERIES")
print(len(late))

print("\n5. ON-TIME DELIVERY PERCENTAGE")
print(f"{on_time_percentage:.2f}%")

print("\n6. LATE DELIVERY PERCENTAGE")
print(f"{late_percentage:.2f}%")

print("\n7. AVERAGE DELIVERY DELAY")
print(f"{average_delay_days:.2f} days")

# Save report
REPORT_DIR.mkdir(parents=True, exist_ok=True)

delivery_summary = pd.DataFrame({
    "Metric": [
        "Total Deliveries Analysed",
        "Average Delivery Days",
        "On-Time Deliveries",
        "Late Deliveries",
        "On-Time Percentage",
        "Late Percentage",
        "Average Delay Days"
    ],
    "Value": [
        total_deliveries,
        round(average_delivery_days, 2),
        len(on_time),
        len(late),
        round(on_time_percentage, 2),
        round(late_percentage, 2),
        round(average_delay_days, 2)
    ]
})

delivery_summary.to_csv(
    REPORT_DIR / "delivery_performance.csv",
    index=False
)

print("\nReport saved:")
print(REPORT_DIR / "delivery_performance.csv")

print("\n" + "=" * 65)
print("          DELIVERY ANALYSIS COMPLETED")
print("=" * 65)
