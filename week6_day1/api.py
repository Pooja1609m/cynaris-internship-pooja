
import re
import sqlite3
import requests

from pathlib import Path
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Vanna SQL Analyst API")

DB_PATH = Path(__file__).resolve().parent / "sales.db"

@app.get("/")
def home():
    return {"message": "SQL Analyst API is running"}

class SQLRequest(BaseModel):
    question: str

@app.post("/cia/sql-analyst")
def sql_analyst(request: SQLRequest):

    if not DB_PATH.exists():
        raise HTTPException(status_code=500, detail="Database not found")

    # Read actual database schema
    connection = sqlite3.connect(DB_PATH)
    connection.execute("PRAGMA query_only = ON")

    columns = connection.execute(
        "PRAGMA table_info(sales)"
    ).fetchall()

    schema = ", ".join(
        f"{column[1]} ({column[2]})" for column in columns
    )

    prompt = f"""
    You are a SQLite SQL analyst.
    Table: sales
    Columns: {schema}

    Question: {request.question}

    Return only one valid SQLite SELECT query.
    Do not include markdown or explanations.
    """

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "qwen2.5:3b",
                "prompt": prompt,
                "stream": False
            },
            timeout=120
        )
        response.raise_for_status()

        sql = response.json()["response"].strip()
        sql = re.sub(r"```sql|```", "", sql).strip()

        if not re.match(r"^SELECT\b", sql, re.IGNORECASE):
            raise HTTPException(
                status_code=400,
                detail="Only SELECT queries are allowed"
            )

        if ";" in sql.rstrip(";"):
            raise HTTPException(
                status_code=400,
                detail="Multiple SQL statements are not allowed"
            )

        result = connection.execute(sql).fetchall()
        names = [
            item[0] for item in connection.execute(
                sql
            ).description
        ]

        return {
            "question": request.question,
            "generated_sql": sql,
            "columns": names,
            "results": result
        }

    except requests.RequestException as error:
        raise HTTPException(status_code=503, detail=str(error))

    except sqlite3.Error as error:
        raise HTTPException(status_code=400, detail=str(error))

    finally:
        connection.close()
