import pandas as pd
import numpy as np
from pathlib import Path

np.random.seed(42)

n = 100_000

regions = ["Karnataka", "Kerala", "Tamil Nadu", "Maharashtra"]
categories = ["Electronics", "Furniture", "Clothing", "Food"]
products = ["Laptop", "Phone", "Chair", "Table", "Shirt", "Shoes", "Rice", "Oil"]

df = pd.DataFrame({
    "sale_id": range(1, n + 1),
    "sale_date": pd.date_range("2024-01-01", periods=n, freq="h"),
    "region": np.random.choice(regions, n),
    "category": np.random.choice(categories, n),
    "product": np.random.choice(products, n),
    "quantity": np.random.randint(1, 20, n),
    "sales_amount": np.random.randint(500, 20000, n),
    "profit": np.random.randint(50, 5000, n)
})

output = Path(__file__).parent / "sales_100k.csv"
df.to_csv(output, index=False)

print("Dataset created successfully!")
print("Rows:", len(df))
print("Columns:", list(df.columns))
print("Saved to:", output)
