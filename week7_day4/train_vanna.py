
import asyncio
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from week6_day1.vanna_agent import agent
from week7_day4.training_examples import TRAINING_EXAMPLES

from vanna.core.tool import ToolContext
from vanna.core.user import User


async def train_vanna():

    user = User(
        id="local_user",
        email="local@example.com",
        group_memberships=["admin", "user"]
    )

    context = ToolContext(
        user=user,
        conversation_id="w7d4_vanna_training",
        request_id="w7d4_training_001",
        agent_memory=agent.agent_memory
    )

    schema = """
    DATABASE: SQLite
    PROJECT: W7D4 CIA SQL Analyst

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
    - Use SQLite-compatible SQL.
    - Never invent column names.
    - Generate SELECT queries only.
    """

    await agent.agent_memory.save_text_memory(
        content=schema,
        context=context
    )

    print("Database schema saved.")

    for example in TRAINING_EXAMPLES:

        await agent.agent_memory.save_tool_usage(
            question=example["question"],
            tool_name="run_sql",
            args={"sql": example["sql"].strip()},
            context=context,
            success=True,
            metadata={"source": "W7D4 Vanna training"}
        )

        print("Trained:", example["question"])

    print("\nW7D4 Vanna training completed!")
    print("Total training examples:", len(TRAINING_EXAMPLES))


if __name__ == "__main__":
    asyncio.run(train_vanna())
