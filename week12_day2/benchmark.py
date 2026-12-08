from pathlib import Path
import time
import statistics
import duckdb
import pandas as pd

BASE = Path(__file__).parent
CSV = BASE / "data" / "sales_100k.csv"
OUTPUT = BASE / "outputs"
OUTPUT.mkdir(exist_ok=True)

# Load data before timing the queries
df = pd.read_csv(CSV, parse_dates=["sale_date"])

con = duckdb.connect()
con.execute("""
    CREATE TABLE sales AS
    SELECT * FROM read_csv_auto(?)
""", [str(CSV)])

tasks = {
    "Sales by region": (
        "SELECT region, SUM(sales_amount) AS total_sales "
        "FROM sales GROUP BY region",
        lambda: df.groupby("region")["sales_amount"].sum()
    ),
    "Sales by category": (
        "SELECT category, SUM(sales_amount) AS total_sales "
        "FROM sales GROUP BY category",
        lambda: df.groupby("category")["sales_amount"].sum()
    ),
    "Monthly sales trend": (
        "SELECT DATE_TRUNC('month', sale_date) AS month, "
        "SUM(sales_amount) AS total_sales FROM sales GROUP BY month",
        lambda: df.groupby(
            df["sale_date"].dt.to_period("M")
        )["sales_amount"].sum()
    )
}

results = []

for task, (sql, pandas_operation) in tasks.items():
    duck_times = []
    pandas_times = []

    for _ in range(5):
        start = time.perf_counter()
        con.execute(sql).fetchall()
        duck_times.append(time.perf_counter() - start)

        start = time.perf_counter()
        pandas_operation()
        pandas_times.append(time.perf_counter() - start)

    duck_median = statistics.median(duck_times)
    pandas_median = statistics.median(pandas_times)

    results.append({
        "task": task,
        "duckdb_seconds": round(duck_median, 6),
        "pandas_seconds": round(pandas_median, 6),
        "faster_tool": "DuckDB" if duck_median < pandas_median else "Pandas"
    })

    print(f"\n{task}")
    print(f"DuckDB: {duck_median:.6f} seconds")
    print(f"Pandas: {pandas_median:.6f} seconds")

benchmark = pd.DataFrame(results)
benchmark.to_csv(OUTPUT / "performance_comparison.csv", index=False)

print("\n--- PERFORMANCE SUMMARY ---")
print(benchmark.to_string(index=False))
print("\nSaved performance_comparison.csv")

con.close()
