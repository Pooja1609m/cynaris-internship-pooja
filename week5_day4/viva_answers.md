# W5D4 Viva Questions and Answers

## 1. What is columnar storage? Why is DuckDB faster than Pandas for analytics?

Columnar storage stores data column by column instead of row by row.
It allows analytical systems to read only the required columns.
DuckDB uses an optimized analytical SQL engine and vectorized
execution, making many analytical queries efficient.

## 2. When would you use DuckDB vs MySQL?

DuckDB is useful for analytical queries, reporting and processing
large datasets locally.

MySQL is useful for transactional applications such as banking,
e-commerce and inventory management.

## 3. What is the difference between OLAP and OLTP?

OLAP stands for Online Analytical Processing.
It is used for reporting, analysis and business intelligence.

OLTP stands for Online Transaction Processing.
It is used for daily transactions such as payments and orders.

## Additional Question: What is Polars?

Polars is a fast DataFrame library written in Rust.
It supports eager and lazy execution and is useful for
large-scale data processing.

## Additional Question: What is lazy execution?

Lazy execution delays computation until the result is requested.
It allows query optimization before execution.
