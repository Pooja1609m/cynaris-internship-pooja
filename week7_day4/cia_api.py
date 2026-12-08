
from pathlib import Path
import sys

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from week7_day4.vanna_agent import agent
from week7_day4.training_examples import TRAINING_EXAMPLES
from vanna.core.user import User, RequestContext
from vanna.core.tool import ToolContext


SCHEMA = """
Database: sales.db
Table: sales
Columns: sale_id, sale_date, region, category, product,
quantity, sales_amount, profit.

Rules:
- Total sales: SUM(sales_amount) across all records.
- Total profit: SUM(profit) across all records.
- Do not add filters unless explicitly requested.
- Use only the sales table and listed columns.
- Use SELECT queries only.
"""


app = FastAPI(
    title="Cynaris W7D4 Vanna SQL Analyst",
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
    user = User(
        id="local_user",
        email="local@example.com",
        group_memberships=["admin", "user"]
    )

    request_context = RequestContext(
        user=user,
        conversation_id="w7d4_api",
        request_id="w7d4_api"
    )

    tool_context = ToolContext(
        user=user,
        conversation_id="w7d4_api",
        request_id="w7d4_api",
        agent_memory=agent.agent_memory
    )

    await agent.agent_memory.save_text_memory(
        SCHEMA,
        request_context
    )

    for example in TRAINING_EXAMPLES:
        await agent.agent_memory.save_tool_usage(
            question=example["question"],
            tool_name="run_sql",
            args={"sql": example["sql"]},
            context=tool_context
        )

    print(f"W7D4 API training completed: {len(TRAINING_EXAMPLES)} examples")


@app.get("/")
def home():
    return {
        "message": "W7D4 Vanna SQL Analyst API is running"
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
        user = User(
            id="local_user",
            email="local@example.com",
            group_memberships=["admin", "user"]
        )

        context = RequestContext(
            user=user,
            conversation_id="w7d4_api",
            request_id="w7d4_api"
        )

        async for component in agent.send_message(
            request_context=context,
            message=question,
            conversation_id="w7d4_api"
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
