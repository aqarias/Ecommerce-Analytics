
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
CLEAN_DIR = BASE_DIR / "data" / "cleaned"
REPORT_DIR = BASE_DIR / "reports"

payments = pd.read_csv(
    CLEAN_DIR / "olist_order_payments_dataset.csv"
)

# Orders by payment type
orders_by_payment = (
    payments.groupby("payment_type")["order_id"]
    .nunique()
    .sort_values(ascending=False)
)

# Payment value by payment type
revenue_by_payment = (
    payments.groupby("payment_type")["payment_value"]
    .sum()
    .sort_values(ascending=False)
)

# Average installments
average_installments = payments["payment_installments"].mean()

# Total payment value
total_payment_value = payments["payment_value"].sum()

print("=" * 65)
print("                 PAYMENT ANALYSIS")
print("=" * 65)

print("\n1. ORDERS BY PAYMENT TYPE")
print(orders_by_payment.to_string())

print("\n2. PAYMENT VALUE BY PAYMENT TYPE")
print(revenue_by_payment.to_string())

print("\n3. AVERAGE PAYMENT INSTALLMENTS")
print(round(average_installments, 2))

print("\n4. TOTAL PAYMENT VALUE")
print(f"R$ {total_payment_value:,.2f}")

# Save reports
REPORT_DIR.mkdir(parents=True, exist_ok=True)

orders_by_payment.to_csv(
    REPORT_DIR / "orders_by_payment_type.csv",
    header=["Total_Orders"]
)

revenue_by_payment.to_csv(
    REPORT_DIR / "payment_value_by_type.csv",
    header=["Payment_Value"]
)

print("\nPayment reports saved successfully.")

print("\n" + "=" * 65)
print("              PAYMENT ANALYSIS COMPLETED")
print("=" * 65)
