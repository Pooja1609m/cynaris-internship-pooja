
import pandas as pd
import sqlite3
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
CSV_PATH = BASE_DIR / "week2_day4" / "cleaned_dataset.csv"
DB_PATH = Path(__file__).resolve().parent / "sales.db"

# Check dataset
if not CSV_PATH.exists():
    raise FileNotFoundError(f"Dataset not found: {CSV_PATH}")

# Load CSV
df = pd.read_csv(CSV_PATH)

# Clean column names
df.columns = df.columns.str.strip().str.lower()

# Create SQLite database
connection = sqlite3.connect(DB_PATH)

# Save data into a table
df.to_sql("sales", connection, if_exists="replace", index=False)

# Verify database
cursor = connection.cursor()
cursor.execute("SELECT COUNT(*) FROM sales")
row_count = cursor.fetchone()[0]

cursor.execute("PRAGMA table_info(sales)")
columns = cursor.fetchall()

print("Database created successfully!")
print("Database:", DB_PATH)
print("Table: sales")
print("Rows:", row_count)
print("Columns:")

for column in columns:
    print("-", column[1])

connection.close()
