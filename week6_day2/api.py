
from pathlib import Path
import sqlite3

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "week6_day1" / "sales.db"

app = FastAPI(
    title="CIA SQL Analyst API",
    description="W6D2 Vanna SQL Analyst Endpoint",
    version="1.0.0"
)


class SQLAnalystRequest(BaseModel):
    question: str


class SQLAnalystResponse(BaseModel):
    question: str
    sql: str
    results: list


def generate_sql(question: str) -> str:
    """Generate SQL for supported sales questions."""

    q = question.lower()

    if "total sales" in q and "region" in q:
        return """
        SELECT region, SUM(sales_amount) AS total_sales
        FROM sales GROUP BY region ORDER BY total_sales DESC
        """

    if "monthly" in q or "month" in q:
        return """
        SELECT strftime('%Y-%m', sale_date) AS month,
               SUM(sales_amount) AS monthly_sales
        FROM sales GROUP BY month ORDER BY month
        """

    if "top" in q and "product" in q:
        return """
        SELECT product, SUM(quantity) AS total_quantity
        FROM sales GROUP BY product
        ORDER BY total_quantity DESC LIMIT 5
        """

    if "profit" in q and "category" in q:
        return """
        SELECT category, SUM(profit) AS total_profit
        FROM sales GROUP BY category ORDER BY total_profit DESC
        """

    if "average profit" in q:
        return "SELECT AVG(profit) AS average_profit FROM sales"

    if "total sales" in q:
        return "SELECT SUM(sales_amount) AS total_sales FROM sales"

    raise ValueError("Question not supported by the SQL analyst.")


@app.post("/cia/sql-analyst", response_model=SQLAnalystResponse)
def sql_analyst(request: SQLAnalystRequest):

    if not request.question.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty")

    try:
        sql = generate_sql(request.question)

        # Read-only database connection
        connection = sqlite3.connect(
            f"file:{DB_PATH.as_posix()}?mode=ro",
            uri=True
        )
        connection.row_factory = sqlite3.Row

        # Only SELECT statements are allowed
        if not sql.strip().upper().startswith("SELECT"):
            raise ValueError("Only SELECT queries are allowed.")

        results = [
            dict(row)
            for row in connection.execute(sql).fetchall()
        ]

        connection.close()

        return {
            "question": request.question,
            "sql": sql.strip(),
            "results": results
        }

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except sqlite3.Error as error:
        raise HTTPException(status_code=500, detail=str(error))
