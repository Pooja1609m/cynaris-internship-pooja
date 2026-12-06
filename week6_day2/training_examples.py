
"""
W6D2 - Custom SQL Training Examples
Vanna Training for Sales Domain
"""

training_examples = [
    {
        "question": "What are the total sales for each region?",
        "sql": """
            SELECT region, SUM(sales_amount) AS total_sales
            FROM sales
            GROUP BY region
            ORDER BY total_sales DESC;
        """
    },
    {
        "question": "Show monthly sales trends.",
        "sql": """
            SELECT strftime('%Y-%m', sale_date) AS month,
                   SUM(sales_amount) AS monthly_sales
            FROM sales
            GROUP BY month
            ORDER BY month;
        """
    },
    {
        "question": "Which are the top 5 selling products?",
        "sql": """
            SELECT product, SUM(quantity) AS total_quantity
            FROM sales
            GROUP BY product
            ORDER BY total_quantity DESC
            LIMIT 5;
        """
    },
    {
        "question": "What is the total profit for each category?",
        "sql": """
            SELECT category, SUM(profit) AS total_profit
            FROM sales
            GROUP BY category
            ORDER BY total_profit DESC;
        """
    },
    {
        "question": "Show average sales amount and profit by region.",
        "sql": """
            SELECT region,
                   AVG(sales_amount) AS average_sales,
                   AVG(profit) AS average_profit
            FROM sales
            GROUP BY region
            ORDER BY average_sales DESC;
        """
    }
]

if __name__ == "__main__":
    print("Total training examples:", len(training_examples))

    for index, example in enumerate(training_examples, start=1):
        print(f"\nExample {index}: {example['question']}")
        print(example["sql"])
