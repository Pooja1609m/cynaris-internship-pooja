# Week 6 Day 4 – CIA API Integration

## Objective

Integrate the Vanna AI SQL analyst with a FastAPI endpoint and connect sales data to PostgreSQL for Superset reporting.

## Implementation

- Developed a FastAPI endpoint: `POST /cia/sql-analyst`.
- Integrated the existing Vanna AI agent.
- Connected the sales database to PostgreSQL.
- Created the `salesdb` database with the `sales` table.
- Verified that the PostgreSQL table contains 120 records.

## Testing

- Vanna natural-language query tests: 10/10 passed.
- CIA API tests: 10/10 passed.
- Test results saved in the `outputs` folder.

## Evidence

- `screenshots/cia_api_server.png`
- `screenshots/cia_api_testing.png`
- `outputs/cia_api_test_results.csv`
- `outputs/query_test_results.csv`

## Technologies

Python, FastAPI, Vanna AI, SQLite, PostgreSQL, Docker, Apache Superset.

## Outcome

Successfully integrated and tested the CIA SQL analyst API and transferred sales data into PostgreSQL for reporting.
