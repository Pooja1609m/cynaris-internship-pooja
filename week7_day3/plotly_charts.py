
import pandas as pd
import plotly.express as px
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "week2_day4" / "cleaned_dataset.csv"
OUTPUT_DIR = Path(__file__).resolve().parent / "charts"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_FILE)
df["sale_date"] = pd.to_datetime(df["sale_date"])

# 1. Sales by region
region_sales = df.groupby("region", as_index=False)["sales_amount"].sum()
fig1 = px.bar(
    region_sales, x="region", y="sales_amount",
    title="Total Sales by Region",
    labels={"sales_amount": "Total Sales", "region": "Region"}
)
fig1.write_html(OUTPUT_DIR / "plotly_region_sales.html")

# 2. Profit by category
category_profit = df.groupby("category", as_index=False)["profit"].sum()
fig2 = px.pie(
    category_profit, names="category", values="profit",
    title="Profit Distribution by Category"
)
fig2.write_html(OUTPUT_DIR / "plotly_category_profit.html")

# 3. Monthly sales trend
df["month"] = df["sale_date"].dt.to_period("M").astype(str)
monthly_sales = df.groupby("month", as_index=False)["sales_amount"].sum()
fig3 = px.line(
    monthly_sales, x="month", y="sales_amount",
    markers=True, title="Monthly Sales Trend"
)
fig3.write_html(OUTPUT_DIR / "plotly_monthly_sales.html")

print("Plotly charts created successfully!")
print(f"Charts saved in: {OUTPUT_DIR}")
