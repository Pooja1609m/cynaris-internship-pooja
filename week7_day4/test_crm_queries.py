import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from week6_day1.vanna_agent import agent
from vanna.core.user.request_context import RequestContext

QUESTIONS = [
    "What are the total sales?",
    "What is the total profit?",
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
    context = RequestContext(metadata={"user_id": "local_user"})
    passed = 0

    for number, question in enumerate(QUESTIONS, 1):
        print(f"\nTEST {number}: {question}")
        try:
            components = []
            async for component in agent.send_message(
                context,
                question,
                conversation_id=f"w6d5_query_{number}"
            ):
                components.append(component)

            for component in components:
                rich = component.rich_component
                if rich and getattr(rich, "type", None) == "dataframe":
                    print("SQL RESULT:", rich.rows)
                    passed += 1
                    break
            else:
                print("No dataframe result returned.")

        except Exception as error:
            print("FAILED:", error)

    print(f"\nAI QUERY TESTS: {passed}/10 returned results")

if __name__ == "__main__":
    asyncio.run(main())
