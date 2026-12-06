
training_examples = [
    {
        "question": "What is the total sales amount?",
        "sql": "SELECT SUM(sales_amount) AS total_sales FROM sales;"
    },
    {
        "question": "Which region has the highest sales?",
        "sql": """
            SELECT region, SUM(sales_amount) AS total_sales
            FROM sales
            GROUP BY region
            ORDER BY total_sales DESC
            LIMIT 1;
        """
    },
    {
        "question": "What are total sales by category?",
        "sql": """
            SELECT category, SUM(sales_amount) AS total_sales
            FROM sales
            GROUP BY category
            ORDER BY total_sales DESC;
        """
    },
    {
        "question": "What is the average profit?",
        "sql": "SELECT AVG(profit) AS average_profit FROM sales;"
    },
    {
        "question": "How many sales records are there?",
        "sql": "SELECT COUNT(*) AS total_records FROM sales;"
    }
]

if __name__ == "__main__":
    print("Training examples prepared:", len(training_examples))

    for number, example in enumerate(training_examples, start=1):
        print(f"\nExample {number}:")
        print("Question:", example["question"])
        print("SQL:", example["sql"].strip())
