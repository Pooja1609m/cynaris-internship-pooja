# DuckDB Performance Optimisation Report

## Objective
Evaluate DuckDB for analytical SQL queries on a generated 100,000-row sales dataset and compare its performance with Pandas.

## Dataset
- Rows: 100,000
- Columns: 8
- Source: data/sales_100k.csv
- Format: CSV

## DuckDB SQL Analysis
Five queries were executed:
1. Total transactions, sales and profit.
2. Sales by region.
3. Sales by category.
4. Monthly sales trend.
5. Top-selling products.

## Main Findings
- Total sales: 1,024,512,216
- Total profit: 252,679,046
- Highest sales region: Maharashtra
- Highest sales category: Electronics

## DuckDB vs Pandas Benchmark

Median query times across five runs:

| Query | DuckDB (seconds) | Pandas (seconds) | Faster |
|---|---:|---:|---|
| Sales by region | 0.012151 | 0.009058 | Pandas |
| Sales by category | 0.011312 | 0.009491 | Pandas |
| Monthly sales | 0.012185 | 0.016224 | DuckDB |

### Interpretation
Pandas performed faster for regional and category aggregations. DuckDB performed faster for monthly aggregation. Results depend on the query, dataset, hardware and execution environment. These timings measure query execution after data loading, not CSV loading time.

## Query Caching
A reusable `query_to_df(sql)` function executes SQL and returns a Pandas DataFrame. Python's `lru_cache` stores results for repeated SQL strings. The repeated region query produced one cache hit.

## Key Concepts for Viva

### 1. What is columnar storage?
Columnar storage keeps values from the same column together. Analytical queries often read only a few columns, so this can reduce unnecessary data reading.

### 2. Why use DuckDB?
DuckDB is an in-process analytical database. It supports SQL, reads files such as CSV directly and is designed for OLAP workloads.

### 3. DuckDB vs traditional databases
DuckDB is commonly embedded in an application for local analytics. Traditional client-server databases such as PostgreSQL are designed for multi-user database services and broader transactional workloads.

### 4. OLAP vs OLTP
- OLAP: Analytical queries, summaries, reports and business trends.
- OLTP: Daily transactions such as inserting orders, updating customer details and processing payments.

## Conclusion
DuckDB successfully loaded and analysed 100,000 CSV records using five SQL queries. The reusable SQL-to-Pandas function and query cache were implemented. Benchmark results showed that performance varies by analytical task.
