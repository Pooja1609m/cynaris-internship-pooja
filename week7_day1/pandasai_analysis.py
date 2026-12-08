
import pandas as pd
import logging
from pathlib import Path
from pandasai import SmartDataframe
from pandasai_litellm.litellm import LiteLLM

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "sales_data.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
LOG_DIR = BASE_DIR / "logs"

OUTPUT_DIR.mkdir(exist_ok=True)
LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / "pandasai_errors.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def main():
    try:
        # Load the sales dataset
        df = pd.read_csv(DATA_FILE)

        print("Dataset loaded successfully!")
        print("Dataset shape:", df.shape)
        print("\nFirst five rows:")
        print(df.head())

        # Connect to local Ollama model
        llm = LiteLLM(
            model="ollama/qwen2.5:3b",
            api_base="http://localhost:11434"
        )

        sdf = SmartDataframe(
            df,
            config={"llm": llm}
        )

        # Ten natural-language questions
        queries = [
            "What is the total sales amount?",
            "What is the total profit?",
            "Which region has the highest sales?",
            "Which product has the highest sales?",
            "What is the average sales amount?",
            "Which category has the highest profit?",
            "What is the total quantity sold?",
            "How many sales records are present?",
            "Which region has the highest average profit?",
            "Show the total sales by category."
        ]

        results = []

        for i, question in enumerate(queries, start=1):
            print(f"\nQuery {i}: {question}")

            try:
                answer = sdf.chat(question)
                answer_text = str(answer)

                # Detect failed or malformed PandasAI responses
                failure_messages = [
                    "Unfortunately, I was not able to get your answer",
                    "Result must be in the format",
                    "No result found"
                ]

                if any(
                    message.lower() in answer_text.lower()
                    for message in failure_messages
                ):
                    raise ValueError(
                        "PandasAI returned an invalid or incomplete answer."
                    )

                print("Answer:", answer_text)

                results.append({
                    "query_number": i,
                    "question": question,
                    "answer": answer_text,
                    "status": "Success"
                })

            except Exception as error:
                print("Query failed:", error)

                logging.exception(
                    "Query %s failed: %s",
                    i,
                    question
                )

                results.append({
                    "query_number": i,
                    "question": question,
                    "answer": str(error),
                    "status": "Failed"
                })

        # Save query results
        results_df = pd.DataFrame(results)

        results_file = (
            OUTPUT_DIR / "pandasai_query_results.csv"
        )

        results_df.to_csv(results_file, index=False)

        print("\nAll queries processed!")
        print("Results saved to:", results_file)

        # Display query summary
        print("\nQuery Summary:")
        print(results_df["status"].value_counts())

        # Display failed queries
        print("\nFailed Queries:")

        failed = results_df[
            results_df["status"] == "Failed"
        ]

        if failed.empty:
            print("No failed queries.")
        else:
            print(
                failed[
                    ["query_number", "question", "answer"]
                ].to_string(index=False)
            )

        print("\nError log location:")
        print(LOG_DIR / "pandasai_errors.log")

    except Exception as error:
        logging.exception("Main program failed")
        print("Program error:", error)


if __name__ == "__main__":
    main()
