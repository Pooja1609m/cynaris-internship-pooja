from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

base = Path(__file__).parent
data = pd.read_csv(base / "outputs" / "performance_comparison.csv")

ax = data.set_index("task")[["duckdb_seconds", "pandas_seconds"]].plot(
    kind="bar", figsize=(10, 6), rot=10
)

ax.set_title("DuckDB vs Pandas Performance (100,000 Rows)")
ax.set_xlabel("Analytical Query")
ax.set_ylabel("Median Execution Time (seconds)")
ax.legend(["DuckDB", "Pandas"])
plt.tight_layout()

output = base / "evidence" / "duckdb_performance_comparison.png"
plt.savefig(output, dpi=150)
plt.close()

print("Evidence chart saved:", output)
