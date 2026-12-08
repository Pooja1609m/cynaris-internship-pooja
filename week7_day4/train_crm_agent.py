import asyncio
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from week6_day1.vanna_agent import agent
from week6_day5.crm_sql_analyst import TRAINING_DATA
from vanna.core.tool import ToolContext
from vanna.core.user import User


async def train_crm_agent():
    user = User(
        id="local_user",
        email="local@example.com",
        group_memberships=["admin", "user"]
    )

    context = ToolContext(
        user=user,
        conversation_id="w6d5_crm_training",
        request_id="w6d5_training_001",
        agent_memory=agent.agent_memory
    )

    schema = """
    DATABASE: SQLite
    PROJECT: W6D5 CRM Natural Language SQL Analyst
    TABLE: sales

    COLUMNS:
    sale_id INTEGER
    sale_date TEXT
    region TEXT
    category TEXT
    product TEXT
    quantity REAL
    sales_amount REAL
    profit REAL

    RULES:
    - Use only the sales table.
    - Total revenue means SUM(sales_amount).
    - Total profit means SUM(profit).
    - Units sold means SUM(quantity).
    - Never invent column names.
    - Use SQLite-compatible SQL.
    - Only generate SELECT queries.
    """

    await agent.agent_memory.save_text_memory(
        content=schema,
        context=context
    )

    for example in TRAINING_DATA:
        await agent.agent_memory.save_tool_usage(
            question=example["question"],
            tool_name="run_sql",
            args={"sql": example["sql"].strip()},
            context=context,
            success=True,
            metadata={"source": "W6D5 CRM training"}
        )
        print("Trained:", example["question"])

    print("\nW6D5 training completed!")
    print("Total examples:", len(TRAINING_DATA))


if __name__ == "__main__":
    asyncio.run(train_crm_agent())
