
import sqlite3
import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "week6_day1" / "sales.db"
OUTPUT_DIR = Path(__file__).resolve().parent / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

queries = [
    ("Total sales", "SELECT SUM(sales_amount) FROM sales"),
    ("Total profit", "SELECT SUM(profit) FROM sales"),
    ("Total units sold", "SELECT SUM(quantity) FROM sales"),
    ("Sales by region", "SELECT region, SUM(sales_amount) FROM sales GROUP BY region"),
    ("Sales by category", "SELECT category, SUM(sales_amount) FROM sales GROUP BY category"),
    ("Top products", "SELECT product, SUM(sales_amount) AS total FROM sales GROUP BY product ORDER BY total DESC LIMIT 5"),
    ("Average sales", "SELECT AVG(sales_amount) FROM sales"),
    ("Highest sale", "SELECT MAX(sales_amount) FROM sales"),
    ("Monthly sales", "SELECT strftime('%Y-%m', sale_date), SUM(sales_amount) FROM sales GROUP BY strftime('%Y-%m', sale_date) ORDER BY 1"),
    ("Profit by region", "SELECT region, SUM(profit) FROM sales GROUP BY region")
]

connection = sqlite3.connect(DB_PATH)
results = []

for question, sql in queries:
    try:
        cursor = connection.execute(sql)
        rows = cursor.fetchall()
        results.append({
            "question": question,
            "sql": sql,
            "status": "PASS",
            "result": str(rows)
        })
        print(f"PASS: {question}")
    except Exception as error:
        results.append({
            "question": question,
            "sql": sql,
            "status": "FAIL",
            "result": str(error)
        })
        print(f"FAIL: {question} - {error}")

connection.close()

output_file = OUTPUT_DIR / "query_test_results.csv"

with open(output_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["question", "sql", "status", "result"]
    )
    writer.writeheader()
    writer.writerows(results)

passed = sum(r["status"] == "PASS" for r in results)

print("\nTesting completed!")
print(f"Passed: {passed}/{len(queries)}")
print(f"Results saved to: {output_file}")
