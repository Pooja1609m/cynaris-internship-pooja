
import csv
import json
from pathlib import Path
from urllib.request import Request, urlopen

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

API_URL = "http://127.0.0.1:8000/cia/sql-analyst"

questions = [
    "What are the total sales?",
    "Which region has the highest sales?",
    "What is the total profit?",
    "Show total sales by category",
    "Show the top 5 products by quantity sold",
    "Show monthly sales trends",
    "Show total profit by region",
    "What is the average sales amount?",
    "Return only the maximum sales amount across all sales records, without grouping by product or region.",
    "What is the total quantity of products sold across all regions?"
]

results = []

for question in questions:
    try:
        payload = json.dumps({"question": question}).encode("utf-8")

        request = Request(
            API_URL,
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST"
        )

        with urlopen(request) as response:
            data = json.loads(response.read().decode("utf-8"))

        results.append({
            "question": question,
            "status": "PASS",
            "sql": data["sql"],
            "columns": json.dumps(data["columns"]),
            "rows": json.dumps(data["rows"]),
            "row_count": data["row_count"]
        })

        print("PASS:", question)

    except Exception as error:
        results.append({
            "question": question,
            "status": "FAIL",
            "sql": "",
            "columns": "",
            "rows": "",
            "row_count": 0
        })

        print("FAIL:", question, error)

output_file = OUTPUT_DIR / "cia_api_test_results.csv"

with open(output_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

passed = sum(row["status"] == "PASS" for row in results)

print("\nAPI testing completed!")
print(f"Passed: {passed}/{len(questions)}")
print("Saved:", output_file)
