
import pandas as pd
from pathlib import Path
from pyecharts.charts import Bar, Pie, Line
from pyecharts import options as opts

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "week2_day4" / "cleaned_dataset.csv"
OUTPUT_DIR = Path(__file__).resolve().parent / "charts"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_FILE)
df["sale_date"] = pd.to_datetime(df["sale_date"])

# 1. Sales by region
region_sales = df.groupby("region")["sales_amount"].sum()

bar = (
    Bar()
    .add_xaxis(region_sales.index.tolist())
    .add_yaxis("Sales", region_sales.tolist())
    .set_global_opts(
        title_opts=opts.TitleOpts(title="Total Sales by Region"),
        xaxis_opts=opts.AxisOpts(name="Region"),
        yaxis_opts=opts.AxisOpts(name="Sales Amount")
    )
)
bar.render(str(OUTPUT_DIR / "echarts_region_sales.html"))

# 2. Profit by category
category_profit = df.groupby("category")["profit"].sum()

pie = (
    Pie()
    .add(
        "Profit",
        [
            (str(category), float(value))
            for category, value in category_profit.items()
        ]
    )
    .set_global_opts(
        title_opts=opts.TitleOpts(title="Profit Distribution by Category")
    )
)
pie.render(str(OUTPUT_DIR / "echarts_category_profit.html"))

# 3. Monthly sales trend
df["month"] = df["sale_date"].dt.to_period("M").astype(str)
monthly_sales = df.groupby("month")["sales_amount"].sum()

line = (
    Line()
    .add_xaxis(monthly_sales.index.tolist())
    .add_yaxis("Monthly Sales", monthly_sales.tolist(), is_smooth=True)
    .set_global_opts(
        title_opts=opts.TitleOpts(title="Monthly Sales Trend"),
        xaxis_opts=opts.AxisOpts(name="Month"),
        yaxis_opts=opts.AxisOpts(name="Sales Amount")
    )
)
line.render(str(OUTPUT_DIR / "echarts_monthly_sales.html"))

print("ECharts visualizations created successfully!")
print(f"Charts saved in: {OUTPUT_DIR}")
