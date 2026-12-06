
"""
W6D2 - Vanna Training
Custom SQL Patterns for Domain Data
"""

import sqlite3
from pathlib import Path

# Database configuration
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "week6_day1" / "sales.db"

def inspect_database():
    """Display database tables and their columns."""

    if not DB_PATH.exists():
        raise FileNotFoundError(f"Database not found: {DB_PATH}")

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    tables = cursor.execute(
        "SELECT name FROM sqlite_master WHERE type='table'"
    ).fetchall()

    print("DATABASE TABLES")

    for (table_name,) in tables:
        print(f"\nTable: {table_name}")

        columns = cursor.execute(
            f'PRAGMA table_info("{table_name}")'
        ).fetchall()

        for column in columns:
            print(f"  {column[1]} - {column[2]}")

    conn.close()


if __name__ == "__main__":
    inspect_database()
