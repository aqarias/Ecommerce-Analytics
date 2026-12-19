
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = Path(__file__).resolve().parent.parent
CLEAN_DIR = BASE_DIR / "data" / "cleaned"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid")

# -------------------------------------------------
# 1. MONTHLY SALES REVENUE
# -------------------------------------------------

orders = pd.read_csv(CLEAN_DIR / "olist_orders_dataset.csv")
items = pd.read_csv(CLEAN_DIR / "olist_order_items_dataset.csv")

sales = pd.merge(
    items,
    orders[["order_id", "order_status", "order_purchase_timestamp"]],
    on="order_id",
    how="left"
)

sales = sales[sales["order_status"] == "delivered"].copy()

sales["order_purchase_timestamp"] = pd.to_datetime(
    sales["order_purchase_timestamp"]
)

sales["month"] = (
    sales["order_purchase_timestamp"]
    .dt.to_period("M")
    .astype(str)
)

monthly_sales = (
    sales.groupby("month")["price"]
    .sum()
)

plt.figure(figsize=(12, 6))
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Delivered Sales Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue (R$)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(REPORT_DIR / "monthly_sales_chart.png", dpi=300)
plt.close()


# -------------------------------------------------
# 2. TOP 10 PRODUCT CATEGORIES
# -------------------------------------------------

categories = pd.read_csv(REPORT_DIR / "top_10_categories.csv")

categories = categories.sort_values("Revenue", ascending=True)

plt.figure(figsize=(12, 7))
sns.barplot(
    x="Revenue",
    y=categories.index,
    data=categories.reset_index()
)
plt.title("Top 10 Product Categories by Delivered Revenue")
plt.xlabel("Revenue (R$)")
plt.ylabel("Product Category")
plt.tight_layout()
plt.savefig(REPORT_DIR / "top_categories_chart.png", dpi=300)
plt.close()


# -------------------------------------------------
# 3. PAYMENT METHODS
# -------------------------------------------------

payments = pd.read_csv(CLEAN_DIR / "olist_order_payments_dataset.csv")

payment_data = (
    payments.groupby("payment_type")["payment_value"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(9, 7))
plt.pie(
    payment_data,
    labels=payment_data.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Payment Value by Payment Method")
plt.tight_layout()
plt.savefig(REPORT_DIR / "payment_methods_chart.png", dpi=300)
plt.close()


# -------------------------------------------------
# 4. DELIVERY PERFORMANCE
# -------------------------------------------------

delivery = pd.read_csv(REPORT_DIR / "delivery_performance.csv")

delivery_data = delivery[
    delivery["Metric"].isin([
        "On-Time Deliveries",
        "Late Deliveries"
    ])
]

plt.figure(figsize=(8, 6))
plt.pie(
    delivery_data["Value"],
    labels=["On Time", "Late"],
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Delivery Performance")
plt.tight_layout()
plt.savefig(REPORT_DIR / "delivery_performance_chart.png", dpi=300)
plt.close()


# -------------------------------------------------
# 5. CUSTOMER REVIEWS
# -------------------------------------------------

reviews = pd.read_csv(REPORT_DIR / "review_distribution.csv")

plt.figure(figsize=(9, 6))
sns.barplot(
    x=reviews.index,
    y=reviews["Total_Reviews"]
)
plt.title("Customer Review Distribution")
plt.xlabel("Review Score")
plt.ylabel("Number of Reviews")
plt.tight_layout()
plt.savefig(REPORT_DIR / "customer_reviews_chart.png", dpi=300)
plt.close()


# -------------------------------------------------
# COMPLETION
# -------------------------------------------------

print("=" * 65)
print("          PYTHON VISUALIZATIONS COMPLETED")
print("=" * 65)

print("\nGenerated charts:")

for file in REPORT_DIR.glob("*_chart.png"):
    print(file.name)

print("\nAll charts saved in:")
print(REPORT_DIR)

print("\n" + "=" * 65)
