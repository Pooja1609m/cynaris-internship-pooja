import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

base = Path("week11_day5")
charts = base / "charts"
charts.mkdir(parents=True, exist_ok=True)

df = pd.read_csv("week2_day4/cleaned_dataset.csv")
df["sale_date"] = pd.to_datetime(df["sale_date"])
df["sales_amount"] = pd.to_numeric(df["sales_amount"])
df["profit"] = pd.to_numeric(df["profit"])

total_sales = df["sales_amount"].sum()
total_profit = df["profit"].sum()
transactions = len(df)
margin = total_profit / total_sales * 100

category = df.groupby("category")["sales_amount"].sum().sort_values(ascending=False)
region = df.groupby("region")["sales_amount"].sum().sort_values(ascending=False)
monthly = df.groupby(df["sale_date"].dt.to_period("M"))["sales_amount"].sum()

top_category = category.index[0]
top_region = region.index[0]
peak_month = str(monthly.idxmax())
avg_order = total_sales / transactions

# Chart 1: Category sales
category.plot(kind="bar", title="Sales by Category", ylabel="Sales Amount")
plt.tight_layout()
plt.savefig(charts / "category_sales.png")
plt.close()

# Chart 2: Monthly sales
monthly.index = monthly.index.astype(str)
monthly.plot(kind="line", marker="o", title="Monthly Sales Trend", ylabel="Sales Amount")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(charts / "monthly_sales.png")
plt.close()

# Chart 3: Regional sales
region.plot(kind="bar", title="Sales by Region", ylabel="Sales Amount")
plt.tight_layout()
plt.savefig(charts / "regional_sales.png")
plt.close()

report = f"""# Stakeholder Report: Five Business Insights

## Executive Summary
This report analyzes {transactions} sales transactions to identify business
performance patterns and opportunities.

## Key Performance Indicators
- Total sales: ?{total_sales:,.2f}
- Total profit: ?{total_profit:,.2f}
- Transactions: {transactions}
- Average transaction value: ?{avg_order:,.2f}
- Overall profit margin: {margin:.2f}%

## Five Business Insights

### 1. Overall Business Performance
The business generated ?{total_sales:,.2f} in sales and
?{total_profit:,.2f} in profit across {transactions} transactions.

**Recommendation:** Monitor sales and profit together to evaluate business growth.

### 2. Category Performance
{top_category} is the highest-sales category, generating
?{category.iloc[0]:,.2f}.

**Recommendation:** Maintain availability of popular products and investigate
cross-selling opportunities with other categories.

### 3. Geographic Performance
{top_region} is the highest-sales region, generating
?{region.iloc[0]:,.2f}.

**Recommendation:** Study successful practices in this region and identify
opportunities to improve performance in other regions.

### 4. Monthly Sales Trend
{peak_month} recorded the highest monthly sales at
?{monthly.max():,.2f}.

**Recommendation:** Review demand patterns during peak months and plan
inventory and promotions accordingly.

### 5. Profitability
The overall profit margin is {margin:.2f}%.

**Recommendation:** Track margins by category and region to identify
areas where costs can be reduced without harming sales.

## Visual Analysis

### Sales by Category
![Category Sales](charts/category_sales.png)

### Monthly Sales Trend
![Monthly Sales](charts/monthly_sales.png)

### Sales by Region
![Regional Sales](charts/regional_sales.png)

## Conclusion
The analysis identifies sales performance, category leadership, regional
opportunities, monthly demand patterns and profitability as key areas for
stakeholder attention.

*Source: cleaned_dataset.csv. Findings are based on the available dataset.*
"""

(base / "stakeholder_report.md").write_text(report, encoding="utf-8")
print("Report and charts generated successfully!")
print("Total sales:", round(total_sales, 2))
print("Total profit:", round(total_profit, 2))
print("Top category:", top_category)
print("Top region:", top_region)
print("Peak month:", peak_month)
