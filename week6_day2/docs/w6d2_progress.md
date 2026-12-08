\# Week 6 Day 2 — Vanna SQL Analyst



\## Objective

Build a natural-language SQL analyst workflow using Vanna, Ollama, and SQLite, and expose a SQL analyst API.



\## Environment

\- Python 3.12

\- Vanna 2.0.2

\- Ollama — qwen2.5:3b

\- SQLite

\- FastAPI



\## Database

Database: `week6\_day1/sales.db`



Table: `sales`



Columns:

\- sale\_id

\- sale\_date

\- region

\- category

\- product

\- quantity

\- sales\_amount

\- profit



\## Training Examples

Created five SQL question-and-query examples covering:

1\. Total sales by region

2\. Monthly sales trends

3\. Top five selling products

4\. Profit by category

5\. Average sales and profit by region



Saved schema information and example tool usage in Vanna's DemoAgentMemory during the training process.



\## SQL Testing

Executed ten SQL validation tests.



\*\*Result: 10/10 tests passed.\*\*



Test coverage:

\- Total sales

\- Sales by region

\- Monthly sales

\- Top products

\- Profit by category

\- Average profit

\- Record count

\- Sales by category

\- Average quantity by region

\- Profitable products



\## API Implementation

Implemented FastAPI endpoint:



`POST /cia/sql-analyst`



Features:

\- Accepts natural-language questions

\- Generates SQL using predefined supported query patterns

\- Executes queries against SQLite

\- Uses read-only database access

\- Returns SQL and query results as JSON



\## API Validation

Tested through FastAPI Swagger UI.



Endpoint: `/cia/sql-analyst`



Test result: HTTP 200



Verified sales by region:

\- Karnataka: 1,674,000

\- Tamil Nadu: 1,140,000

\- Kerala: 876,000



\## Implementation Note

The Vanna agent was configured with Ollama and SQLite, and five example tool usages were saved in demo memory. Automatic retrieval of those examples into SQL generation remains a limitation under investigation.



The current FastAPI endpoint uses predefined SQL patterns and is not directly powered by LLM-generated SQL.



\## Outcome

Completed the five-example training script, ten SQL validation tests, and a successfully tested SQL analyst API endpoint.



