# Week 6 Day 2 – Vanna Training

## Objective

Build a SQL analyst workflow using Vanna 2.0.2, Ollama and SQLite.

## Database Details

- Database: sales.db
- Table: sales
- Columns: sale_id, sale_date, region, category, product, quantity, sales_amount, profit.

## Vanna Configuration

- Vanna version: 2.0.2
- LLM: qwen2.5:3b
- LLM runtime: Ollama
- Database: SQLite

## Custom SQL Training Patterns

1. Total sales by region.
2. Monthly sales trends.
3. Top-selling products.
4. Category-wise profit.
5. Average sales and profit by region.

## API Endpoint

POST /cia/sql-analyst

The endpoint accepts a natural-language question and returns SQL query results.

## Validation

- SQL examples are checked against the SQLite database.
- Ten analytical SQL test cases are prepared.
- API endpoint is tested using FastAPI Swagger documentation.
- Read-only SQL execution is intended.

## Learning Outcomes

- Understanding domain-specific SQL patterns.
- Connecting an LLM with a relational database.
- Converting natural-language questions into SQL.
- Validating generated SQL.
- Exposing an SQL analyst API using FastAPI.

## Future Improvements

- Integrate Vanna agent memory with SQL example retrieval.
- Add stronger SQL validation and query limits.
- Improve API error handling and logging.
