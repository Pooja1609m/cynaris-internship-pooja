import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from week6_day1.vanna_agent import agent
from vanna.core.user.request_context import RequestContext

async def main():
    context = RequestContext(metadata={"user_id": "local_user"})

    async for component in agent.send_message(
        context,
        "What are the total sales? Generate and execute the SQL query.",
        conversation_id="w6d5_test"
    ):
        print("\nAI RESPONSE:")
        print(component)

asyncio.run(main())
