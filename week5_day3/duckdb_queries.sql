
-- W5D3: DuckDB Analytical SQL Queries

-- Query 1: Calculate total sales
SELECT SUM(sales_amount) AS total_sales
FROM sales;

-- Query 2: Total sales by region
SELECT
    region,
    SUM(sales_amount) AS total_sales
FROM sales
GROUP BY region
ORDER BY total_sales DESC;

-- Query 3: Total sales by category
SELECT
    category,
    SUM(sales_amount) AS total_sales
FROM sales
GROUP BY category
ORDER BY total_sales DESC;

-- Query 4: Calculate average profit
SELECT AVG(profit) AS average_profit
FROM sales;

-- Query 5: Count high-value sales
SELECT COUNT(*) AS high_value_sales
FROM sales
WHERE sales_amount > 2000;
