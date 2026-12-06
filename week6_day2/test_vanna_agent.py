import asyncio
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from week6_day1.vanna_agent import agent
from week6_day2.train_vanna import train_agent
from vanna.core.user import RequestContext


async def main():

    # Train memory first
    await train_agent()

    print("\nTesting Vanna AI Agent...")

    question = "What are the total sales for each region?"

    print("\nQuestion:", question)
    print("\nAgent response:")

    async for component in agent.send_message(
        request_context=RequestContext(),
        message=question
    ):
        print(component)


if __name__ == "__main__":
    asyncio.run(main())