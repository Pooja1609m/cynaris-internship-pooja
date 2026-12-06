from pathlib import Path
import sys

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from week6_day1.vanna_agent import agent
from week6_day5.train_crm_agent import train_crm_agent
from vanna.core.user.request_context import RequestContext

app = FastAPI(
    title="Cynaris W6D5 Natural Language SQL Analyst",
    description="AI-powered SQL analysis using Vanna and Qwen",
    version="1.0.0"
)


class SQLRequest(BaseModel):
    question: str


class SQLResponse(BaseModel):
    question: str
    sql: str
    columns: list
    rows: list
    row_count: int


@app.on_event("startup")
async def startup():
    await train_crm_agent()


@app.get("/")
def home():
    return {
        "message": "W6D5 Natural Language SQL Analyst API is running"
    }


@app.post("/cia/sql-analyst", response_model=SQLResponse)
async def sql_analyst(request: SQLRequest):

    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    generated_sql = None
    columns = []
    rows = []

    try:
        context = RequestContext(
            metadata={"user_id": "local_user"}
        )

        async for component in agent.send_message(
            request_context=context,
            message=question,
            conversation_id="w6d5_api"
        ):
            rich = getattr(component, "rich_component", None)

            if rich is None:
                continue

            component_name = type(rich).__name__

            if component_name == "StatusCardComponent":
                metadata = getattr(rich, "metadata", {})
                if isinstance(metadata, dict):
                    generated_sql = metadata.get("sql", generated_sql)

            elif component_name == "DataFrameComponent":
                columns = getattr(rich, "columns", [])
                rows = getattr(rich, "rows", [])

        if not generated_sql:
            raise HTTPException(
                status_code=422,
                detail="Vanna did not generate or execute SQL."
            )

        return SQLResponse(
            question=question,
            sql=generated_sql,
            columns=columns,
            rows=rows,
            row_count=len(rows)
        )

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
