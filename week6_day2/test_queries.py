
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "week6_day1" / "sales.db"

queries = [
    ("Total sales", """
        SELECT SUM(sales_amount) AS total_sales FROM sales;
    """),
    ("Sales by region", """
        SELECT region, SUM(sales_amount) AS total_sales
        FROM sales GROUP BY region ORDER BY total_sales DESC;
    """),
    ("Monthly sales", """
        SELECT strftime('%Y-%m', sale_date) AS month,
               SUM(sales_amount) AS monthly_sales
        FROM sales GROUP BY month ORDER BY month;
    """),
    ("Top 5 products", """
        SELECT product, SUM(quantity) AS total_quantity
        FROM sales GROUP BY product
        ORDER BY total_quantity DESC LIMIT 5;
    """),
    ("Profit by category", """
        SELECT category, SUM(profit) AS total_profit
        FROM sales GROUP BY category ORDER BY total_profit DESC;
    """),
    ("Average profit", """
        SELECT AVG(profit) AS average_profit FROM sales;
    """),
    ("Total sales records", """
        SELECT COUNT(*) AS total_records FROM sales;
    """),
    ("Sales by category", """
        SELECT category, SUM(sales_amount) AS total_sales
        FROM sales GROUP BY category;
    """),
    ("Average quantity by region", """
        SELECT region, AVG(quantity) AS average_quantity
        FROM sales GROUP BY region;
    """),
    ("Top 5 profitable products", """
        SELECT product, SUM(profit) AS total_profit
        FROM sales GROUP BY product
        ORDER BY total_profit DESC LIMIT 5;
    """)
]

def main():
    conn = sqlite3.connect(DB_PATH)
    passed = 0

    for number, (question, sql) in enumerate(queries, 1):
        try:
            result = conn.execute(sql).fetchall()
            print(f"\nTEST {number}: {question}")
            print("PASS")
            print("Result:", result[:3])
            passed += 1
        except sqlite3.Error as error:
            print(f"\nTEST {number}: {question}")
            print("FAIL:", error)

    conn.close()

    print(f"\nFINAL RESULT: {passed}/10 tests passed")

if __name__ == "__main__":
    main()
