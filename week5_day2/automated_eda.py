
import os
import pandas as pd
import sweetviz as sv
from autoviz import AutoViz_Class

# Folder paths
DATA_PATH = "week2_day4/cleaned_dataset.csv"
REPORT_DIR = "week5_day2/reports"
OUTPUT_DIR = "week5_day2/outputs"

os.makedirs(REPORT_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Load dataset and recognize dates
df = pd.read_csv(DATA_PATH, parse_dates=["sale_date"])

print("Dataset loaded successfully!")
print("Dataset shape:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nMissing values:")
print(df.isnull().sum())

# -------------------------
# 1. AUTOVIZ
# -------------------------

print("\nGenerating AutoViz report...")

AV = AutoViz_Class()

AV.AutoViz(
    filename="",
    sep=",",
    depVar="",
    dfte=df,
    header=0,
    verbose=1,
    lowess=False,
    chart_format="html",
    max_rows_analyzed=150000,
    max_cols_analyzed=30,
    save_plot_dir=OUTPUT_DIR
)

print("AutoViz charts saved in outputs folder!")

# -------------------------
# 2. SWEETVIZ
# -------------------------

print("\nGenerating SweetViz report...")

report = sv.analyze(df)

report.show_html(
    filepath=os.path.join(REPORT_DIR, "sweetviz_report.html"),
    open_browser=False
)

print("SweetViz report saved successfully!")

print("\nW5D2 completed successfully!")
