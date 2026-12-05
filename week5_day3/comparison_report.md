# W5D3: Pandas vs DuckDB vs Polars

## Objective

Compare Pandas, DuckDB and Polars for analytical processing of a 100,000-row CSV dataset.

## Comparison Table

| Criteria       | Pandas                             | DuckDB                                                                  | Polars                    |
| -------------- | ---------------------------------- | ----------------------------------------------------------------------- | ------------------------- |
| Type           | Python DataFrame library           | In-process SQL database                                                 | DataFrame library         |
| Query Language | Python                             | SQL                                                                     | Python API                |
| Performance    | Good for small and medium datasets | Efficient analytical SQL processing                                     | Fast DataFrame processing |
| Memory Usage   | Can require more memory            | Supports efficient analytical processing and larger-than-memory queries | Efficient memory handling |
| Best Use Case  | Data cleaning and manipulation     | SQL analytics on CSV and Parquet                                        | Fast data transformations |

## Analysis

Pandas provides a simple and familiar interface for data analysis. DuckDB allows SQL queries directly on analytical datasets without requiring a separate database server. Polars provides fast DataFrame operations and supports lazy execution.

## Benchmark Results

Execution times are recorded in `outputs/benchmark_results.csv`.

Actual execution time depends on hardware, memory, library versions and workload.

## Validation

All three libraries were used to perform five analytical operations:

1. Total sales
2. Regional sales
3. Category-wise sales
4. Average profit
5. High-value sales count

The results were validated using Python assertions.

## Conclusion

DuckDB is suitable for SQL-based analytical workloads. Pandas is useful for general data manipulation, while Polars is suitable for fast DataFrame processing. The best choice depends on dataset size, workload and development requirements.
