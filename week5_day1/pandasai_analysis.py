
import logging
from pathlib import Path

import pandas as pd
from pandasai import SmartDataframe
from pandasai.llm.local_llm import LocalLLM

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "week2_day4" / "cleaned_dataset.csv"
OUTPUT_DIR = BASE_DIR / "week5_day1" / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

# Configure error logging
logging.basicConfig(
    filename=BASE_DIR / "week5_day1" / "error_log.txt",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def main():
    print("W5D1 - PandasAI Analysis")
    print("-" * 40)

    # Load dataset
    if not DATA_FILE.exists():
        print(f"Dataset not found: {DATA_FILE}")
        return

    df = pd.read_csv(DATA_FILE)

    required_columns = [
        "sale_date", "region", "category",
        "product", "quantity", "sales_amount", "profit"
    ]

    missing = [col for col in required_columns if col not in df.columns]

    if missing:
        print("Missing columns:", missing)
        return

    df["sale_date"] = pd.to_datetime(df["sale_date"], errors="coerce")

    print("Dataset loaded successfully!")
    print("Rows:", len(df))
    print("Columns:", list(df.columns))
    print("\nDataset preview:")
    print(df.head())

    # Configure local Ollama model
    llm = LocalLLM(
        api_base="http://localhost:11434/v1",
        model="llama3.2"
    )

    smart_df = SmartDataframe(
        df,
        config={
            "llm": llm,
            "verbose": False
        }
    )

    # Ten natural-language questions
    queries = [
        "What is the total sales amount?",
        "Which region has the highest total sales?",
        "Which product has the highest sales?",
        "Which category has the highest total profit?",
        "What is the average sales amount?",
        "Which region has the highest average profit?",
        "What is the total quantity sold?",
        "Show total sales for each category.",
        "Which month has the highest sales?",
        "Show the top 5 products based on total sales."
    ]

    results = []

    print("\nRunning 10 PandasAI queries...")

    for i, query in enumerate(queries, start=1):
        print(f"\nQuery {i}: {query}")

        try:
            answer = smart_df.chat(query)
            print("Answer:", answer)

            results.append(
                f"Query {i}: {query}\nAnswer: {answer}\n"
            )

        except Exception as error:
            print("Query failed:", error)

            logging.exception(
                "PandasAI query %s failed: %s", i, query
            )

            results.append(
                f"Query {i}: {query}\nError: {error}\n"
            )

    # Save PandasAI results
    results_file = OUTPUT_DIR / "pandasai_results.txt"

    results_file.write_text(
        "\n".join(results),
        encoding="utf-8"
    )

    print("\nPandasAI results saved.")

    # Three manual Pandas comparisons
    print("\nManual Pandas comparisons")

    manual_results = {
    "Total sales by region":
        df.groupby("region")["sales_amount"].sum(),

    "Total sales by category":
        df.groupby("category")["sales_amount"].sum(),

    "Total profit by category":
        df.groupby("category")["profit"].sum()
}
    

    comparison_file = OUTPUT_DIR / "manual_pandas_results.txt"

    with open(comparison_file, "w", encoding="utf-8") as file:
        for question, result in manual_results.items():
            print(f"\n{question}:")
            print(result)

            file.write(f"\n{question}\n")
            file.write(result.to_string())
            file.write("\n")

    print("\nManual Pandas results saved.")
    print("\nW5D1 analysis completed!")

if __name__ == "__main__":
    main()
