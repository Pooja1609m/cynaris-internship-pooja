
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "week2_day4" / "cleaned_dataset.csv"
OUTPUT_DIR = Path(__file__).resolve().parent / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_FILE)
df["sale_date"] = pd.to_datetime(df["sale_date"])

# Business KPIs
total_sales = df["sales_amount"].sum()
total_profit = df["profit"].sum()
total_orders = len(df)

# Category analysis
category_sales = (
    df.groupby("category")["sales_amount"]
    .sum()
    .sort_values(ascending=False)
)

# Monthly trend
df["month"] = df["sale_date"].dt.to_period("M").astype(str)
monthly_sales = df.groupby("month")["sales_amount"].sum()

# Save analysis outputs
category_sales.to_csv(OUTPUT_DIR / "category_sales.csv")
monthly_sales.to_csv(OUTPUT_DIR / "monthly_sales.csv")

# Create charts
plt.figure(figsize=(9, 5))
category_sales.plot(kind="bar")
plt.title("Sales Performance by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "category_sales.png")
plt.close()

plt.figure(figsize=(10, 5))
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "monthly_sales.png")
plt.close()

# Identify key findings
best_category = category_sales.idxmax()
best_month = monthly_sales.idxmax()

report = f"""
# Data Storytelling Report

## 1. Business Context
The business wants to understand sales performance and identify
opportunities to improve revenue and profitability.

## 2. Key Performance Indicators
- Total sales: {total_sales:,.2f}
- Total profit: {total_profit:,.2f}
- Total transactions: {total_orders}

## 3. Main Insights
- Highest-performing category: {best_category}
- Highest-sales month: {best_month}
- The category and monthly trend charts provide evidence
  for understanding business performance.

## 4. Business Impact
Understanding category performance helps the company allocate
resources and plan sales strategies. Monthly trends support
better inventory and promotional planning.

## 5. Recommendations
- Study the best-performing category and maintain its strengths.
- Investigate low-performing categories for improvement.
- Use monthly sales trends to plan inventory and promotions.
- Monitor profit alongside revenue before making decisions.

## 6. Conclusion
Data storytelling converts sales figures into clear business
insights and actionable recommendations.
"""

(OUTPUT_DIR / "storytelling_report.md").write_text(report, encoding="utf-8")

print("Data storytelling analysis completed!")
print(f"Total sales: {total_sales:,.2f}")
print(f"Total profit: {total_profit:,.2f}")
print(f"Transactions: {total_orders}")
print(f"Best category: {best_category}")
print(f"Best month: {best_month}")
print("Reports and charts saved in week11_day1/outputs/")
