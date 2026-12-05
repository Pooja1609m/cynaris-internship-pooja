
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Create output folders
os.makedirs("week5_day5/outputs", exist_ok=True)
os.makedirs("week5_day5/plots", exist_ok=True)
os.makedirs("week5_day5/reports", exist_ok=True)

# Load dataset
DATA_PATH = "week2_day4/cleaned_dataset.csv"
df = pd.read_csv(DATA_PATH)

print("=" * 50)
print("AI-POWERED EXPLORATORY DATA ANALYSIS")
print("=" * 50)

# 1. Dataset inspection
print("\n1. DATASET INFORMATION")
print("Shape:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nData Types:\n", df.dtypes)
print("\nFirst 5 Rows:\n", df.head())

# 2. Data quality analysis
print("\n2. DATA QUALITY")
print("Missing Values:\n", df.isnull().sum())
print("Duplicate Rows:", df.duplicated().sum())

quality = pd.DataFrame({
    "Column": df.columns,
    "Data Type": df.dtypes.astype(str).values,
    "Missing Values": df.isnull().sum().values,
    "Unique Values": df.nunique().values
})

quality.to_csv(
    "week5_day5/outputs/data_quality_report.csv",
    index=False
)

# 3. Statistical analysis
numeric_df = df.select_dtypes(include="number")

print("\n3. STATISTICAL SUMMARY")
print(numeric_df.describe())

numeric_df.describe().to_csv(
    "week5_day5/outputs/statistical_summary.csv"
)

# 4. Business analysis
insights = []

if "region" in df.columns and "sales_amount" in df.columns:
    region_sales = df.groupby("region")["sales_amount"].sum()
    region_sales.to_csv(
        "week5_day5/outputs/region_sales.csv"
    )
    insights.append(
        f"Highest sales region: {region_sales.idxmax()} "
        f"with sales of {region_sales.max():.2f}"
    )

if "category" in df.columns and "sales_amount" in df.columns:
    category_sales = df.groupby("category")["sales_amount"].sum()
    category_sales.to_csv(
        "week5_day5/outputs/category_sales.csv"
    )
    insights.append(
        f"Top sales category: {category_sales.idxmax()} "
        f"with sales of {category_sales.max():.2f}"
    )

if "sales_amount" in df.columns:
    insights.append(
        f"Average sales amount: {df['sales_amount'].mean():.2f}"
    )
    insights.append(
        f"Total sales amount: {df['sales_amount'].sum():.2f}"
    )

# 5. AI-assisted insight generation
print("\n4. BUSINESS INSIGHTS")

if not insights:
    insights.append(
        "Explore the statistical summary and data quality report "
        "to identify important business patterns."
    )

for insight in insights:
    print("-", insight)

with open(
    "week5_day5/reports/business_insights.txt",
    "w",
    encoding="utf-8"
) as file:
    file.write("AI-ASSISTED BUSINESS INSIGHTS\n\n")
    for insight in insights:
        file.write("- " + insight + "\n")

# 6. Visualizations
sns.set_theme(style="whitegrid")

for column in numeric_df.columns:
    plt.figure(figsize=(8, 5))
    sns.histplot(df[column].dropna(), kde=True)
    plt.title(f"Distribution of {column}")
    plt.xlabel(column)
    plt.ylabel("Frequency")
    plt.tight_layout()

    plt.savefig(
        f"week5_day5/plots/{column}_distribution.png"
    )
    plt.close()

# 7. Correlation heatmap
if len(numeric_df.columns) > 1:
    plt.figure(figsize=(10, 6))
    sns.heatmap(
        numeric_df.corr(),
        annot=True,
        cmap="coolwarm",
        fmt=".2f"
    )
    plt.title("Business Data Correlation Heatmap")
    plt.tight_layout()
    plt.savefig("week5_day5/plots/correlation_heatmap.png")
    plt.close()

print("\nEDA COMPLETED SUCCESSFULLY!")
print("Check week5_day5/outputs/")
print("Check week5_day5/plots/")
print("Check week5_day5/reports/")
