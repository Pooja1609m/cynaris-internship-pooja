import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "week6_day1" / "sales.db"


TRAINING_DATA = [
    {
        "question": "What are the total sales?",
        "sql": "SELECT SUM(sales_amount) AS total_sales FROM sales;"
    },
    {
        "question": "Which region has the highest sales?",
        "sql": "SELECT region, SUM(sales_amount) AS total_sales FROM sales GROUP BY region ORDER BY total_sales DESC;"
    },
    {
        "question": "What is the total profit?",
        "sql": "SELECT SUM(profit) AS total_profit FROM sales;"
    },
    {
        "question": "Which category generates the highest revenue?",
        "sql": "SELECT category, SUM(sales_amount) AS revenue FROM sales GROUP BY category ORDER BY revenue DESC;"
    },
    {
        "question": "How many sales records are present?",
        "sql": "SELECT COUNT(*) AS total_records FROM sales;"
    }
]


def execute_sql(sql):
    if not sql.strip().lower().startswith("select"):
        raise ValueError("Only SELECT queries are allowed.")

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    try:
        result = conn.execute(sql).fetchall()
        return [dict(row) for row in result]
    finally:
        conn.close()


def get_schema():
    conn = sqlite3.connect(DB_PATH)
    try:
        return conn.execute("PRAGMA table_info(sales)").fetchall()
    finally:
        conn.close()


if __name__ == "__main__":
    print("W6D5 SQL Analyst")
    print("Database:", DB_PATH)
    print("Training examples:", len(TRAINING_DATA))
    print("Schema:", get_schema())
    print("Sample result:", execute_sql(TRAINING_DATA[0]["sql"]))
