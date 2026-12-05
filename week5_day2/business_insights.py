
import pandas as pd

df = pd.read_csv("week2_day4/cleaned_dataset.csv")

# Insight 1: Sales by region
print("\n1. SALES BY REGION")
print(
    df.groupby("region")["sales_amount"]
    .sum()
    .sort_values(ascending=False)
)

# Insight 2: Profit by category
print("\n2. PROFIT BY CATEGORY")
print(
    df.groupby("category")["profit"]
    .sum()
    .sort_values(ascending=False)
)

# Insight 3: Monthly sales
print("\n3. MONTHLY SALES")
df["sale_date"] = pd.to_datetime(df["sale_date"])

print(
    df.groupby(df["sale_date"].dt.to_period("M"))["sales_amount"]
    .sum()
)
