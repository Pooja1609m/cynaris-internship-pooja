# W6D1 – API Testing Evidence

## API Endpoint

POST /cia/sql-analyst

## Local Server

http://127.0.0.1:8000

## Test Cases

| No. | Natural Language Question                 | Expected Result      |
| --- | ----------------------------------------- | -------------------- |
| 1   | What is the total sales amount?           | Total sales value    |
| 2   | Which region has the highest total sales? | Highest sales region |
| 3   | Show total sales by category              | Category-wise sales  |
| 4   | What is the average profit?               | Average profit       |
| 5   | How many sales records are there?         | Record count         |
| 6   | What is the total quantity sold?          | Total quantity       |
| 7   | Which product has the highest sales?      | Top product          |
| 8   | Show sales by region                      | Regional sales       |
| 9   | Show monthly sales                        | Monthly sales        |
| 10  | What is the average sales amount?         | Average sales        |

## Verification

Results must be checked against manually written SQL queries.

## Technology

- Python
- Vanna
- Ollama
- SQLite
- FastAPI
