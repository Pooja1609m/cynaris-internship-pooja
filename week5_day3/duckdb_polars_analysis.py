
import os
import time
import pandas as pd
import duckdb
import polars as pl

# Create output folder
os.makedirs("week5_day3/outputs", exist_ok=True)

# --------------------------------
# 1. Generate 100K row dataset
# --------------------------------

DATA_FILE = "week5_day3/sales_100k.csv"

if not os.path.exists(DATA_FILE):
    df = pd.DataFrame({
        "sale_id": range(1, 100001),
        "region": ["South", "North", "East", "West"] * 25000,
        "category": ["Electronics", "Furniture", "Clothing", "Food"] * 25000,
        "quantity": [2, 3, 4, 5] * 25000,
        "sales_amount": [2000, 3000, 1500, 1000] * 25000,
        "profit": [400, 600, 300, 200] * 25000
    })
    df.to_csv(DATA_FILE, index=False)

print("Dataset created successfully!")

# --------------------------------
# 2. Pandas analysis and benchmark
# --------------------------------

start = time.perf_counter()

pdf = pd.read_csv(DATA_FILE)

pandas_results = {
    "total_sales": pdf["sales_amount"].sum(),
    "region_sales": pdf.groupby("region")["sales_amount"].sum().to_dict(),
    "category_sales": pdf.groupby("category")["sales_amount"].sum().to_dict(),
    "average_profit": pdf["profit"].mean(),
    "high_value_sales": len(pdf[pdf["sales_amount"] > 2000])
}

pandas_time = time.perf_counter() - start

print("\nPANDAS RESULTS")
print(pandas_results)
print("Pandas time:", round(pandas_time, 5), "seconds")

# --------------------------------
# 3. DuckDB analysis and benchmark
# --------------------------------

start = time.perf_counter()

con = duckdb.connect(database=":memory:")

con.execute("""
    CREATE TABLE sales AS
    SELECT * FROM read_csv_auto(?)
""", [DATA_FILE])

duckdb_results = {
    "total_sales": con.execute(
        "SELECT SUM(sales_amount) FROM sales"
    ).fetchone()[0],

    "region_sales": dict(con.execute(
        "SELECT region, SUM(sales_amount) FROM sales GROUP BY region"
    ).fetchall()),

    "category_sales": dict(con.execute(
        "SELECT category, SUM(sales_amount) FROM sales GROUP BY category"
    ).fetchall()),

    "average_profit": con.execute(
        "SELECT AVG(profit) FROM sales"
    ).fetchone()[0],

    "high_value_sales": con.execute(
        "SELECT COUNT(*) FROM sales WHERE sales_amount > 2000"
    ).fetchone()[0]
}

duckdb_time = time.perf_counter() - start

print("\nDUCKDB RESULTS")
print(duckdb_results)
print("DuckDB time:", round(duckdb_time, 5), "seconds")

# --------------------------------
# 4. Polars analysis and benchmark
# --------------------------------

start = time.perf_counter()

pldf = pl.read_csv(DATA_FILE)

polars_results = {
    "total_sales": pldf.select(
        pl.col("sales_amount").sum()
    ).item(),

    "region_sales": dict(
        pldf.group_by("region").agg(
            pl.col("sales_amount").sum()
        ).iter_rows()
    ),

    "category_sales": dict(
        pldf.group_by("category").agg(
            pl.col("sales_amount").sum()
        ).iter_rows()
    ),

    "average_profit": pldf.select(
        pl.col("profit").mean()
    ).item(),

    "high_value_sales": pldf.filter(
        pl.col("sales_amount") > 2000
    ).height
}

polars_time = time.perf_counter() - start

print("\nPOLARS RESULTS")
print(polars_results)
print("Polars time:", round(polars_time, 5), "seconds")

# --------------------------------
# 5. Validate results
# --------------------------------

assert pandas_results["total_sales"] == duckdb_results["total_sales"]
assert pandas_results["total_sales"] == polars_results["total_sales"]

assert pandas_results["region_sales"] == duckdb_results["region_sales"]
assert pandas_results["region_sales"] == polars_results["region_sales"]

assert pandas_results["category_sales"] == duckdb_results["category_sales"]
assert pandas_results["category_sales"] == polars_results["category_sales"]

assert pandas_results["high_value_sales"] == duckdb_results["high_value_sales"]
assert pandas_results["high_value_sales"] == polars_results["high_value_sales"]

assert abs(pandas_results["average_profit"] - duckdb_results["average_profit"]) < 0.001
assert abs(pandas_results["average_profit"] - polars_results["average_profit"]) < 0.001

print("\nALL THREE LIBRARIES PRODUCED MATCHING RESULTS!")

# --------------------------------
# 6. Save benchmark comparison
# --------------------------------

benchmark = pd.DataFrame({
    "Library": ["Pandas", "DuckDB", "Polars"],
    "Execution_Time_Seconds": [
        pandas_time, duckdb_time, polars_time
    ]
})

benchmark.to_csv(
    "week5_day3/outputs/benchmark_results.csv",
    index=False
)

print("\nBENCHMARK COMPARISON")
print(benchmark.to_string(index=False))

# Save results
with open("week5_day3/outputs/analysis_results.txt", "w") as f:
    f.write("100K ROW DATA ANALYSIS\n\n")
    f.write("Pandas:\n" + str(pandas_results) + "\n\n")
    f.write("DuckDB:\n" + str(duckdb_results) + "\n\n")
    f.write("Polars:\n" + str(polars_results) + "\n\n")
    f.write("All three libraries passed validation.\n")

con.close()

print("\nAnalysis completed successfully!")
