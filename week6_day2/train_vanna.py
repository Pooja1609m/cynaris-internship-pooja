
import asyncio
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from week6_day1.vanna_agent import agent
from week6_day2.training_examples import training_examples
from vanna.core.tool import ToolContext
from vanna.core.user import User


async def train_agent():

    user = User(
        id="local_user",
        email="local@example.com",
        group_memberships=["admin", "user"]
    )

    context = ToolContext(
        user=user,
        conversation_id="w6d2_training",
        request_id="training_001",
        agent_memory=agent.agent_memory
    )

    schema = """
    SQLite database table: sales

    Columns:
    sale_id, sale_date, region, category,
    product, quantity, sales_amount, profit.

    Important:
    - Total sales = SUM(sales_amount)
    - Total profit = SUM(profit)
    - Units sold = SUM(quantity)
    - Monthly trends use sale_date.
    - Never use a column named sales.
    """

    await agent.agent_memory.save_text_memory(
        content=schema,
        context=context
    )

    for example in training_examples:
        await agent.agent_memory.save_tool_usage(
            question=example["question"],
            tool_name="run_sql",
            args={"sql": example["sql"].strip()},
            context=context,
            success=True,
            metadata={"source": "W6D2 SQL training example"}
        )

        print("Saved:", example["question"])

    print("\nVanna training examples saved successfully!")
    print("Total examples:", len(training_examples))


if __name__ == "__main__":
    asyncio.run(train_agent())
