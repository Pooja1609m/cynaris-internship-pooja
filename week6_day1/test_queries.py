
import sqlite3
import pandas as pd
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "sales.db"

queries = [
    ("Total sales",
     "SELECT SUM(sales_amount) FROM sales"),

    ("Average sales",
     "SELECT AVG(sales_amount) FROM sales"),

    ("Total profit",
     "SELECT SUM(profit) FROM sales"),

    ("Average profit",
     "SELECT AVG(profit) FROM sales"),

    ("Total records",
     "SELECT COUNT(*) FROM sales"),

    ("Sales by region",
     "SELECT region, SUM(sales_amount) FROM sales GROUP BY region"),

    ("Sales by category",
     "SELECT category, SUM(sales_amount) FROM sales GROUP BY category"),

    ("Top selling product",
     "SELECT product, SUM(sales_amount) AS total FROM sales GROUP BY product ORDER BY total DESC LIMIT 1"),

    ("Total quantity sold",
     "SELECT SUM(quantity) FROM sales"),

    ("Monthly sales",
     "SELECT strftime('%Y-%m', sale_date) AS month, SUM(sales_amount) FROM sales GROUP BY month ORDER BY month")
]

connection = sqlite3.connect(DB_PATH)

results = []

for question, sql in queries:
    try:
        df = pd.read_sql_query(sql, connection)
        print("\nQuestion:", question)
        print("SQL:", sql)
        print("Result:")
        print(df.to_string(index=False))

        results.append({
            "question": question,
            "sql": sql,
            "status": "PASS",
            "result": df.to_json(orient="records")
        })

    except Exception as error:
        print("\nQuestion:", question)
        print("ERROR:", error)

        results.append({
            "question": question,
            "sql": sql,
            "status": "FAIL",
            "result": str(error)
        })

connection.close()

output_path = Path(__file__).resolve().parent / "query_verification.csv"
pd.DataFrame(results).to_csv(output_path, index=False)

print("\nVerification complete!")
print("Report saved:", output_path)
