import os
import pandas as pd
import sweetviz as sv
from ydata_profiling import ProfileReport
from autoviz.AutoViz_Class import AutoViz_Class

# Paths
DATA_FILE = "day5_sales.csv"
OUTPUT_DIR = "week7_day2/reports"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_FILE)
df["sale_date"] = pd.to_datetime(df["sale_date"])

print("Dataset loaded:", df.shape)

# 1. YDATA PROFILING
print("\nGenerating ydata-profiling report...")
profile = ProfileReport(df, title="Sales Dataset - YData Profiling", explorative=True)
profile.to_file(os.path.join(OUTPUT_DIR, "ydata_profile_report.html"))

# 2. SWEETVIZ
print("\nGenerating SweetViz report...")
sweet_report = sv.analyze(df)
sweet_report.show_html(
    filepath=os.path.join(OUTPUT_DIR, "sweetviz_report.html"),
    open_browser=False
)

# 3. AUTOVIZ
print("\nGenerating AutoViz charts...")
AV = AutoViz_Class()
AV.AutoViz(
    filename="",
    sep=",",
    depVar="sales_amount",
    dfte=df,
    header=0,
    verbose=1,
    lowess=False,
    chart_format="html",
    max_rows_analyzed=150000,
    max_cols_analyzed=30,
    save_plot_dir=OUTPUT_DIR
)

# 4. BASIC INSIGHTS
print("\n--- BASIC DATASET INSIGHTS ---")
print("Total records:", len(df))
print("Missing values:", int(df.isnull().sum().sum()))
print("Duplicate rows:", int(df.duplicated().sum()))
print("\nTotal sales:", df["sales_amount"].sum())
print("Total profit:", df["profit"].sum())
print("\nSales by region:")
print(df.groupby("region")["sales_amount"].sum().sort_values(ascending=False))
print("\nSales by category:")
print(df.groupby("category")["sales_amount"].sum().sort_values(ascending=False))

print("\nAll EDA reports generated successfully!")
