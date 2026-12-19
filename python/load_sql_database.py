import pandas as pd
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "cleaned"
SQL_DIR = BASE_DIR / "sql"

SQL_DIR.mkdir(exist_ok=True)
DB_PATH = SQL_DIR / "ecommerce.db"

datasets = {
    "customers": "olist_customers_dataset.csv",
    "geolocation": "olist_geolocation_dataset.csv",
    "orders": "olist_orders_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "order_payments": "olist_order_payments_dataset.csv",
    "order_reviews": "olist_order_reviews_dataset.csv",
    "products": "olist_products_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "category_translation": "product_category_name_translation.csv"
}

text_columns = {
    "customers": ["customer_id", "customer_unique_id", "customer_city", "customer_state"],
    "geolocation": ["geolocation_city", "geolocation_state"],
    "orders": ["order_id", "customer_id", "order_status"],
    "order_items": ["order_id", "product_id", "seller_id"],
    "order_payments": ["order_id", "payment_type"],
    "order_reviews": ["review_id", "order_id"],
    "products": ["product_id", "product_category_name"],
    "sellers": ["seller_id", "seller_city", "seller_state"],
    "category_translation": ["product_category_name", "product_category_name_english"]
}

print("Starting SQLite database creation...\n")

with sqlite3.connect(DB_PATH) as conn:

    for table_name, filename in datasets.items():

        file_path = DATA_DIR / filename

        if not file_path.exists():
            print(f"File not found: {filename}")
            continue

        print(f"Loading: {filename}")

        first_chunk = True
        total_rows = 0

        for chunk in pd.read_csv(
            file_path,
            chunksize=50000,
            dtype={col: "string" for col in text_columns[table_name]}
        ):

            chunk.to_sql(
                table_name,
                conn,
                if_exists="replace" if first_chunk else "append",
                index=False
            )

            total_rows += len(chunk)
            first_chunk = False

        print(f"Imported {total_rows:,} rows into {table_name}\n")

    print("Database created successfully!")

print(f"Database location: {DB_PATH}")
