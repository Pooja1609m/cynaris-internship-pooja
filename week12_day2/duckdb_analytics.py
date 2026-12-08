from pathlib import Path
from functools import lru_cache
import duckdb
import pandas as pd

BASE_DIR = Path(__file__).parent
CSV_PATH = BASE_DIR / "data" / "sales_100k.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

con = duckdb.connect()

# Load CSV directly into DuckDB
con.execute("""
    CREATE TABLE sales AS
    SELECT * FROM read_csv_auto(?)
""", [str(CSV_PATH)])

print("Loaded rows:", con.execute("SELECT COUNT(*) FROM sales").fetchone()[0])

# Reusable SQL-to-Pandas function with query caching
@lru_cache(maxsize=32)
def _cached_query(sql):
    return con.execute(sql).df()

def query_to_df(sql: str) -> pd.DataFrame:
    """Execute SQL in DuckDB and return a Pandas DataFrame."""
    return _cached_query(sql).copy()

# Five analytical SQL queries
queries = {
    "total_sales": """
        SELECT COUNT(*) AS transactions,
               SUM(sales_amount) AS total_sales,
               SUM(profit) AS total_profit
        FROM sales
    """,
    "sales_by_region": """
        SELECT region, SUM(sales_amount) AS total_sales
        FROM sales GROUP BY region ORDER BY total_sales DESC
    """,
    "sales_by_category": """
        SELECT category, SUM(sales_amount) AS total_sales
        FROM sales GROUP BY category ORDER BY total_sales DESC
    """,
    "monthly_sales": """
        SELECT DATE_TRUNC('month', sale_date) AS month,
               SUM(sales_amount) AS total_sales
        FROM sales GROUP BY month ORDER BY month
    """,
    "top_products": """
        SELECT product, SUM(quantity) AS units_sold,
               SUM(sales_amount) AS total_sales
        FROM sales GROUP BY product
        ORDER BY total_sales DESC LIMIT 10
    """
}

for name, sql in queries.items():
    result = query_to_df(sql)
    result.to_csv(OUTPUT_DIR / f"{name}.csv", index=False)
    print(f"\n--- {name.upper()} ---")
    print(result.to_string(index=False))

# Demonstrate query cache
query_to_df(queries["sales_by_region"])
print("\nCache information:", _cached_query.cache_info())

con.close()
print("\nDuckDB analytics completed successfully!")
