
import pandas as pd
import os

OUTPUT_DIR = "week5_day4/outputs"

# Read benchmark results
duck_pandas = pd.read_csv(
    f"{OUTPUT_DIR}/duckdb_pandas_benchmark.csv"
)

polars = pd.read_csv(
    f"{OUTPUT_DIR}/polars_benchmark.csv"
)

# Merge all benchmark results
comparison = pd.merge(
    duck_pandas,
    polars,
    on="Query"
)

comparison.to_csv(
    f"{OUTPUT_DIR}/final_benchmark_comparison.csv",
    index=False
)

print("FINAL PERFORMANCE COMPARISON")
print(comparison.to_string(index=False))

print("\nAverage execution times:")
print(
    comparison[
        [
            "DuckDB_Time_Seconds",
            "Pandas_Time_Seconds",
            "Polars_Time_Seconds"
        ]
    ].mean()
)

print("\nBenchmark comparison completed!")
