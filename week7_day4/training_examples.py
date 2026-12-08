
TRAINING_EXAMPLES = [
    {
        "question": "What is the total sales amount?",
        "sql": "SELECT SUM(sales_amount) AS total_sales FROM sales;"
    },
    {
        "question": "What is the total profit?",
        "sql": "SELECT SUM(profit) AS total_profit FROM sales;"
    },
    {
        "question": "Show total sales by region",
        "sql": "SELECT region, SUM(sales_amount) AS total_sales FROM sales GROUP BY region;"
    },
    {
        "question": "Which product category has the highest sales?",
        "sql": "SELECT category, SUM(sales_amount) AS total_sales FROM sales GROUP BY category ORDER BY total_sales DESC LIMIT 1;"
    },
    {
        "question": "How many sales records are present?",
        "sql": "SELECT COUNT(*) AS total_records FROM sales;"
    }
]
