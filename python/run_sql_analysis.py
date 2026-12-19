import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "sql" / "ecommerce.db"
SQL_FILE = BASE_DIR / "sql" / "analysis_queries.sql"

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

sql_text = SQL_FILE.read_text(encoding="utf-8-sig")

queries = [
    q.strip()
    for q in sql_text.split(";")
    if q.strip()
]

print("\n========== E-COMMERCE SQL ANALYSIS ==========\n")

for number, query in enumerate(queries, start=1):
    try:
        cursor.execute(query)
        rows = cursor.fetchall()

        print(f"\nQUERY {number}")
        print("-" * 60)

        if cursor.description:
            columns = [col[0] for col in cursor.description]
            print(" | ".join(columns))

            for row in rows[:15]:
                print(" | ".join(str(value) for value in row))

            if len(rows) > 15:
                print(f"... and {len(rows) - 15} more rows")

    except sqlite3.Error as error:
        print(f"\nQUERY {number} ERROR: {error}")

conn.close()

print("\n========== ANALYSIS COMPLETED ==========")
