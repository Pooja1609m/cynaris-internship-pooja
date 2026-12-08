
import re
from pathlib import Path
from types import SimpleNamespace

from vanna import Agent
from vanna.integrations.ollama import OllamaLlmService
from vanna.integrations.sqlite import SqliteRunner
from vanna.integrations.local.agent_memory import DemoAgentMemory

from vanna.core.registry import ToolRegistry
from vanna.core.user import UserResolver, User, RequestContext
from vanna.tools import RunSqlTool


BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "week6_day1" / "sales.db"


class SimpleUserResolver(UserResolver):
    async def resolve_user(self, request_context: RequestContext) -> User:
        return User(
            id="local_user",
            email="local@example.com",
            group_memberships=["admin", "user"]
        )


class SchemaAwareSqliteRunner(SqliteRunner):

    async def run_sql(self, args, context):
        sql = args.sql.strip()

        # Correct invented table names.
        sql = re.sub(
            r"\b(sales_data|sales_table)\b",
            "sales",
            sql,
            flags=re.IGNORECASE
        )

        # Correct the commonly hallucinated revenue column.
        sql = re.sub(
            r"\bSUM\s*\(\s*sales\s*\)",
            "SUM(sales_amount)",
            sql,
            flags=re.IGNORECASE
        )

        # This project permits read-only queries only.
        if not re.match(r"^\s*SELECT\b", sql, flags=re.IGNORECASE):
            raise ValueError("Only SELECT queries are allowed.")

        print("\nSQL sent to SQLite:", sql)

        corrected_args = SimpleNamespace(sql=sql)

        return await super().run_sql(corrected_args, context)


llm = OllamaLlmService(
    model="qwen2.5:3b",
    host="http://localhost:11434"
)

sql_runner = SchemaAwareSqliteRunner(
    database_path=str(DB_PATH)
)

sql_tool = RunSqlTool(
    sql_runner=sql_runner,
    custom_tool_description=(
        "Execute read-only SQL queries against a SQLite database. "
        "The exact table is sales. "
        "Available columns are sale_id, sale_date, region, category, "
        "product, quantity, sales_amount and profit. "
        "Revenue uses sales_amount. "
        "Use SELECT queries only."
    )
)

tools = ToolRegistry()
tools.register_local_tool(
    sql_tool,
    access_groups=["admin", "user"]
)

agent_memory = DemoAgentMemory(max_items=100)

agent = Agent(
    llm_service=llm,
    tool_registry=tools,
    user_resolver=SimpleUserResolver(),
    agent_memory=agent_memory
)

print("W7D4 Vanna agent created successfully!")
print("Database:", DB_PATH)
print("Table: sales")
print("SQL correction and SELECT-only protection enabled.")
