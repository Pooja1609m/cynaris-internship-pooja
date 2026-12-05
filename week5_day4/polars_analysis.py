
import os
import time
import polars as pl

# File paths
DATA_PATH = "week5_day4/data/sales_100k.csv"
OUTPUT_DIR = "week5_day4/outputs"

os.makedirs(OUTPUT_DIR, exist_ok=True)

# Load CSV using Polars
start = time.perf_counter()

df = pl.read_csv(DATA_PATH, try_parse_dates=True)

load_time = time.perf_counter() - start

print("Dataset loaded successfully!")
print("Shape:", df.shape)
print("Polars loading time:", round(load_time, 6), "seconds")

# Five analytical operations
operations = {
    "Q1_Total_Sales_By_Region": lambda: (
        df.group_by("region")
        .agg(pl.col("sales_amount").sum().alias("total_sales"))
        .sort("total_sales", descending=True)
    ),

    "Q2_Sales_By_Category": lambda: (
        df.group_by("category")
        .agg(pl.col("sales_amount").sum().alias("total_sales"))
        .sort("total_sales", descending=True)
    ),

    "Q3_Monthly_Sales": lambda: (
        df.with_columns(
            pl.col("order_date").dt.strftime("%Y-%m").alias("month")
        )
        .group_by("month")
        .agg(pl.col("sales_amount").sum().alias("total_sales"))
        .sort("month")
    ),

    "Q4_Average_Profit_By_Region": lambda: (
        df.group_by("region")
        .agg(pl.col("profit").mean().alias("average_profit"))
        .sort("average_profit", descending=True)
    ),

    "Q5_Top_Products": lambda: (
        df.group_by("product")
        .agg(pl.col("sales_amount").sum().alias("total_sales"))
        .sort("total_sales", descending=True)
    )
}

benchmark_results = []

# Execute all five operations
for name, operation in operations.items():

    start = time.perf_counter()
    result = operation()
    execution_time = time.perf_counter() - start

    # Save results
    result.write_csv(f"{OUTPUT_DIR}/{name}_polars.csv")

    benchmark_results.append({
        "Query": name,
        "Polars_Time_Seconds": round(execution_time, 6)
    })

    print("\n", name)
    print(result.head())
    print("Execution time:", round(execution_time, 6), "seconds")

# Save benchmark
benchmark_df = pl.DataFrame(benchmark_results)

benchmark_df.write_csv(
    f"{OUTPUT_DIR}/polars_benchmark.csv"
)

print("\nPolars analysis completed successfully!")
print(benchmark_df)
