
import sqlite3
import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "week6_day1" / "sales.db"
OUTPUT_DIR = BASE_DIR / "week6_day4" / "outputs"
CSV_PATH = OUTPUT_DIR / "sales_data.csv"

OUTPUT_DIR.mkdir(exist_ok=True)

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("SELECT * FROM sales")
rows = cursor.fetchall()

columns = [description[0] for description in cursor.description]

with open(CSV_PATH, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(columns)
    writer.writerows(rows)

conn.close()

print("Export completed!")
print("Total records:", len(rows))
print("Saved to:", CSV_PATH)
