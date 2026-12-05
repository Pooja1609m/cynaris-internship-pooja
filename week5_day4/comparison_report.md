# Pandas vs DuckDB vs Polars

## Objective

Compare three popular data processing tools using
the same 100,000-row sales dataset.

## Dataset

- Total rows: 100,000
- Total columns: 8
- Format: CSV

## Tools Compared

| Criteria    | Pandas                             | DuckDB                       | Polars                             |
| ----------- | ---------------------------------- | ---------------------------- | ---------------------------------- |
| Processing  | In-memory DataFrame                | SQL analytical engine        | DataFrame engine                   |
| Syntax      | Python                             | SQL                          | Python expressions                 |
| Storage     | Row-based DataFrame representation | Columnar query execution     | Columnar DataFrame                 |
| Best Use    | Data cleaning and analysis         | Analytical SQL queries       | High-performance DataFrames        |
| Performance | Good for moderate datasets         | Excellent for analytical SQL | Excellent for DataFrame operations |

## Five Analytical Operations

1. Total sales by region
2. Sales by category
3. Monthly sales trends
4. Average profit by region
5. Top-selling products

## Performance Benchmark

Execution times are recorded in:
outputs/final_benchmark_comparison.csv

All three tools were evaluated using the same dataset.

## Observations

- Pandas provides simple and familiar Python operations.
- DuckDB allows efficient analytical queries using SQL.
- Polars provides expressive DataFrame operations and
  supports lazy execution.
- Actual performance depends on hardware, data size,
  query complexity and implementation.

## Conclusion

Pandas, DuckDB and Polars are useful data analysis tools.
DuckDB is suitable for SQL-based analytical workloads,
Polars is useful for high-performance DataFrame processing,
and Pandas is widely used for general-purpose data analysis.
