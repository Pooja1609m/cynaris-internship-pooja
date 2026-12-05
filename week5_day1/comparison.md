# PandasAI vs Manual Pandas Comparison

## Objective

Compare natural-language data analysis using PandasAI with traditional Pandas operations.

## Comparison 1: Total Sales by Region

- **PandasAI query:** Which region has the highest total sales?
- **Manual method:** `groupby("region")["sales_amount"].sum()`
- **Accuracy:** To be verified using actual outputs.

## Comparison 2: Total Sales by Category

- **PandasAI query:** Show total sales for each category.
- **Manual method:** `groupby("category")["sales_amount"].sum()`
- **Accuracy:** To be verified using actual outputs.

## Comparison 3: Total Profit by Category

- **PandasAI query:** Which category has the highest total profit?
- **Manual method:** `groupby("category")["profit"].sum()`
- **Accuracy:** To be verified using actual outputs.

## Conclusion

PandasAI allows users to analyze data using natural language. Manual Pandas provides more control and reproducibility. AI-generated results should be checked against manual calculations.
