
import pandas as pd
import numpy as np
import os

# Create output directory
os.makedirs("week5_day4/data", exist_ok=True)

# Generate reproducible data
np.random.seed(42)

n = 100000

data = {
    "order_id": range(1, n + 1),
    "region": np.random.choice(
        ["North", "South", "East", "West"], n
    ),
    "category": np.random.choice(
        ["Electronics", "Furniture", "Clothing", "Food"], n
    ),
    "product": np.random.choice(
        ["Laptop", "Phone", "Chair", "Table", "Shirt", "Rice"], n
    ),
    "quantity": np.random.randint(1, 11, n),
    "sales_amount": np.random.uniform(500, 50000, n).round(2),
    "profit": np.random.uniform(50, 10000, n).round(2),
    "order_date": np.random.choice(
        pd.date_range("2025-01-01", "2026-12-31"), n
    )
}

df = pd.DataFrame(data)

# Save CSV
df.to_csv("week5_day4/data/sales_100k.csv", index=False)

print("Dataset generated successfully!")
print("Rows:", len(df))
print("Columns:", len(df.columns))
print(df.head())
