from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

repo = Path(__file__).resolve().parents[1]
data_path = repo / "week12_day2" / "data" / "sales_100k.csv"

data = pd.read_csv(data_path)
numeric = data.select_dtypes(include="number")
summary = numeric.sum().sort_values(ascending=False).head(8)

fig, ax = plt.subplots(figsize=(10, 5))
summary.plot(kind="bar", ax=ax)
ax.set_title("Capstone Demo - Numeric Data Summary")
ax.set_ylabel("Total Value")
ax.set_xlabel("Dataset Fields")
plt.xticks(rotation=35, ha="right")
plt.tight_layout()

output = repo / "week12_day5" / "evidence" / "capstone_data_summary.png"
plt.savefig(output, dpi=150)
plt.close()

print("Rows analysed:", len(data))
print("Evidence saved:", output)
