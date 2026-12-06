import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

df = pd.read_csv(BASE_DIR / "sales_data.csv")
ai_results = pd.read_csv(
    BASE_DIR / "outputs" / "pandasai_query_results.csv"
)

comparisons = [
    {
        "question_number": 1,
        "question": "What is the total sales amount?",
        "manual_answer": df["sales_amount"].sum()
    },
    {
        "question_number": 2,
        "question": "What is the total profit?",
        "manual_answer": df["profit"].sum()
    },
    {
        "question_number": 3,
        "question": "Which region has the highest sales?",
        "manual_answer": df.groupby("region")["sales_amount"].sum().idxmax()
    }
]

results = []

for item in comparisons:
    ai_row = ai_results[
        ai_results["query_number"] == item["question_number"]
    ]

    ai_answer = (
        str(ai_row.iloc[0]["answer"])
        if not ai_row.empty else "No result"
    )

    manual_answer = item["manual_answer"]
    normalized_ai = ai_answer.lower().strip()

    if item["question_number"] in [1, 2]:
        try:
            ai_value = float(
                normalized_ai.replace(",", "")
            )
            is_correct = abs(
                ai_value - float(manual_answer)
            ) < 0.01
        except ValueError:
            is_correct = False
    else:
        is_correct = (
            str(manual_answer).lower() in normalized_ai
            and "error" not in normalized_ai
            and "unfortunately" not in normalized_ai
        )

    results.append({
        "question": item["question"],
        "pandasai_answer": ai_answer,
        "manual_pandas_answer": str(manual_answer),
        "accuracy": "Correct" if is_correct else "Needs Review"
    })

comparison_df = pd.DataFrame(results)

output_file = (
    BASE_DIR / "outputs" / "pandas_vs_manual_comparison.csv"
)
comparison_df.to_csv(output_file, index=False)

print("\nPandasAI vs Manual Pandas Comparison")
print(comparison_df.to_string(index=False))
print("\nSaved:", output_file)