
import sys
import asyncio
import csv
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from week7_day4.vanna_agent import agent
from week7_day4.training_examples import TRAINING_EXAMPLES

from vanna.core.user import User, RequestContext
from vanna.core.tool import ToolContext


BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

RESULT_FILE = OUTPUT_DIR / "ai_query_test_results.csv"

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

QUESTIONS = [
    "What are the total sales?",
    "What is the total profit across all sales records? Do not add any filters.",
    "How many sales records are present?",
    "What is the average sales amount?",
    "What is the highest sale amount?",
    "What is the lowest sale amount?",
    "Which region has the highest sales?",
    "Which category generates the highest revenue?",
    "Show me the top 5 products by sales.",
    "Show monthly sales totals."
]


async def main():

    user = User(
        id="local_user",
        email="local@example.com",
        group_memberships=["admin", "user"]
    )

    request_context = RequestContext(
        user=user,
        conversation_id="w7d4_test",
        request_id="w7d4_test"
    )

    tool_context = ToolContext(
        user=user,
        conversation_id="w7d4_test",
        request_id="w7d4_test",
        agent_memory=agent.agent_memory
    )

    print("\n=== W7D4 VANNA TRAINING ===")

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

    print(f"Training completed: {len(TRAINING_EXAMPLES)} examples")

    results = []

    print("\n=== W7D4 AI QUERY TESTS ===")

    for index, question in enumerate(QUESTIONS, start=1):

        print(f"\nTEST {index}: {question}")

        generated_sql = ""
        query_rows = []
        answer = ""

        try:
            async for component in agent.send_message(
                request_context,
                question,
                conversation_id=f"w7d4_test_{index}"
            ):

                # Vanna wraps the actual component here.
                rich = getattr(component, "rich_component", None)

                if rich is None:
                    continue

                metadata = getattr(rich, "metadata", None)

                if isinstance(metadata, dict) and metadata.get("sql"):
                    generated_sql = metadata["sql"]

                # SQL is stored in StatusCardComponent metadata.
                if getattr(rich, "title", "") == "Executing run_sql":
                    if isinstance(metadata, dict):
                        generated_sql = metadata.get("sql", generated_sql)

                # Read rows from DataFrameComponent.
                rows = getattr(rich, "rows", None)

                if rows is not None:
                    query_rows = rows
                    print("ROWS:", rows)

                # Capture final answer text.
                content = getattr(rich, "content", None)
                if content:
                    answer = str(content)

                message = getattr(rich, "message", None)
                if message:
                    print("MESSAGE:", message)

                description = getattr(rich, "description", None)
                if description:
                    print("DESCRIPTION:", description)

                if isinstance(metadata, dict) and metadata.get("sql"):
                    print("SQL:", metadata["sql"])

            # A result must contain actual rows.
            passed = bool(query_rows)

            # Validate total profit strictly.
            if index == 2:

                normalized_sql = "".join(
                    generated_sql.lower().split()
                ).rstrip(";")

                expected_sql = (
                    "selectsum(profit)astotal_profitfromsales"
                )

                correct_sql = normalized_sql == expected_sql

                correct_value = (
                    len(query_rows) == 1
                    and query_rows[0].get("total_profit") == 576000.0
                )

                passed = correct_sql and correct_value

                print("GENERATED SQL:", generated_sql)
                print("EXPECTED PROFIT: 576000.0")
                print("PROFIT VALIDATION:", "PASS" if passed else "FAIL")

            print("TEST STATUS:", "PASS" if passed else "FAIL")

            results.append({
                "test_number": index,
                "question": question,
                "generated_sql": generated_sql,
                "result": str(query_rows) if query_rows else answer,
                "status": "PASS" if passed else "FAIL"
            })

        except Exception as error:

            print("TEST ERROR:", error)

            results.append({
                "test_number": index,
                "question": question,
                "generated_sql": generated_sql,
                "result": str(error),
                "status": "FAIL"
            })

    with open(RESULT_FILE, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "test_number",
                "question",
                "generated_sql",
                "result",
                "status"
            ]
        )

        writer.writeheader()
        writer.writerows(results)

    passed_count = sum(
        row["status"] == "PASS" for row in results
    )

    print("\n==============================")
    print("W7D4 TESTING COMPLETED")
    print(f"Passed: {passed_count}/10")
    print(f"Failed: {10 - passed_count}/10")
    print("Training examples:", len(TRAINING_EXAMPLES))
    print("Results saved:", RESULT_FILE)
    print("==============================")


if __name__ == "__main__":
    asyncio.run(main())
