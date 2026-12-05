
from pathlib import Path

from vanna import Agent
from vanna.integrations.ollama import OllamaLlmService
from vanna.integrations.sqlite import SqliteRunner
from vanna.integrations.local.agent_memory import DemoAgentMemory

from vanna.core.registry import ToolRegistry
from vanna.core.user import UserResolver, User, RequestContext

from vanna.tools import RunSqlTool


# Database path
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "sales.db"


# Simple user resolver
class SimpleUserResolver(UserResolver):
    async def resolve_user(self, request_context: RequestContext) -> User:
        return User(
            id="local_user",
            email="local@example.com",
            group_memberships=["admin", "user"]
        )


# Connect Ollama
llm = OllamaLlmService(
    model="qwen2.5:3b",
    host="http://localhost:11434"
)


# Connect SQLite
sql_tool = RunSqlTool(
    sql_runner=SqliteRunner(
        database_path=str(DB_PATH)
    )
)


# Register tools
tools = ToolRegistry()
tools.register_local_tool(
    sql_tool,
    access_groups=["admin", "user"]
)


# Memory
agent_memory = DemoAgentMemory(max_items=100)


# Create agent
agent = Agent(
    llm_service=llm,
    tool_registry=tools,
    user_resolver=SimpleUserResolver(),
    agent_memory=agent_memory
)


print("Vanna AI agent created successfully!")
print("AI Model: qwen2.5:3b")
print("Database:", DB_PATH)
