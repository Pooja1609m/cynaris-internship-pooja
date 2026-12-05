
import os
import time
import pandas as pd
import duckdb

# File paths
DATA_PATH = "week5_day4/data/sales_100k.csv"
OUTPUT_DIR = "week5_day4/outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Load dataset into Pandas
df = pd.read_csv(DATA_PATH)
df["order_date"] = pd.to_datetime(df["order_date"])

# Load CSV into DuckDB
con = duckdb.connect(database=":memory:")
con.execute("""
    CREATE TABLE sales AS
    SELECT * FROM read_csv_auto(?)
""", [DATA_PATH])

# Five DuckDB SQL queries
queries = {
    "Q1_Total_Sales_By_Region": """
        SELECT region, ROUND(SUM(sales_amount), 2) AS total_sales
        FROM sales GROUP BY region ORDER BY total_sales DESC
    """,

    "Q2_Sales_By_Category": """
        SELECT category, ROUND(SUM(sales_amount), 2) AS total_sales
        FROM sales GROUP BY category ORDER BY total_sales DESC
    """,

    "Q3_Monthly_Sales": """
        SELECT STRFTIME(order_date, '%Y-%m') AS month,
               ROUND(SUM(sales_amount), 2) AS total_sales
        FROM sales GROUP BY month ORDER BY month
    """,

    "Q4_Average_Profit_By_Region": """
        SELECT region, ROUND(AVG(profit), 2) AS average_profit
        FROM sales GROUP BY region ORDER BY average_profit DESC
    """,

    "Q5_Top_Products": """
        SELECT product, ROUND(SUM(sales_amount), 2) AS total_sales
        FROM sales GROUP BY product ORDER BY total_sales DESC
    """
}

# Equivalent Pandas operations
pandas_operations = {
    "Q1_Total_Sales_By_Region": lambda: (
        df.groupby("region", as_index=False)["sales_amount"]
        .sum().sort_values("sales_amount", ascending=False)
    ),

    "Q2_Sales_By_Category": lambda: (
        df.groupby("category", as_index=False)["sales_amount"]
        .sum().sort_values("sales_amount", ascending=False)
    ),

    "Q3_Monthly_Sales": lambda: (
        df.assign(month=df["order_date"].dt.strftime("%Y-%m"))
        .groupby("month", as_index=False)["sales_amount"].sum()
        .sort_values("month")
    ),

    "Q4_Average_Profit_By_Region": lambda: (
        df.groupby("region", as_index=False)["profit"]
        .mean().sort_values("profit", ascending=False)
    ),

    "Q5_Top_Products": lambda: (
        df.groupby("product", as_index=False)["sales_amount"]
        .sum().sort_values("sales_amount", ascending=False)
    )
}

benchmark_results = []

# Execute and benchmark both tools
for name, sql in queries.items():

    start = time.perf_counter()
    duck_result = con.execute(sql).df()
    duck_time = time.perf_counter() - start

    start = time.perf_counter()
    pandas_result = pandas_operations[name]()
    pandas_time = time.perf_counter() - start

    # Save DuckDB results
    duck_result.to_csv(
        f"{OUTPUT_DIR}/{name}.csv", index=False
    )

    benchmark_results.append({
        "Query": name,
        "DuckDB_Time_Seconds": round(duck_time, 6),
        "Pandas_Time_Seconds": round(pandas_time, 6)
    })

    print(f"\n{name}")
    print("DuckDB result:")
    print(duck_result.head())
    print("DuckDB time:", round(duck_time, 6), "seconds")
    print("Pandas time:", round(pandas_time, 6), "seconds")

# Save benchmark report
benchmark_df = pd.DataFrame(benchmark_results)
benchmark_df.to_csv(
    f"{OUTPUT_DIR}/duckdb_pandas_benchmark.csv",
    index=False
)

print("\nBenchmark completed successfully!")
print(benchmark_df)

con.close()
