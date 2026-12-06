
import asyncio
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from week6_day1.vanna_agent import agent
from vanna.core.user.request_context import RequestContext

async def main():
    context = RequestContext(metadata={"user_id": "local_user"})

    async for component in agent.send_message(
        context,
        "What are the total sales? Generate and execute the SQL query.",
        conversation_id="w7d4_debug"
    ):
        print("\nCOMPONENT TYPE:", type(component))
        print("COMPONENT:", repr(component))
        print("RICH COMPONENT:", repr(getattr(component, "rich_component", None)))
        print("TEXT:", repr(getattr(component, "text", None)))

asyncio.run(main())
