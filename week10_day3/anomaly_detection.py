
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.ensemble import IsolationForest
from pathlib import Path

# Create output directories
OUTPUT_DIR = Path("week10_day3/outputs")
DATA_DIR = Path("week10_day3/data")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
DATA_DIR.mkdir(parents=True, exist_ok=True)

# Generate simulated Indian retail transaction data
np.random.seed(42)

normal_sales = np.random.normal(5000, 800, 200)

# Add unusual transactions
anomalies = np.array([12000, 15000, 200, 18000, 100, 14000])

sales = np.concatenate([normal_sales, anomalies])

df = pd.DataFrame({
    "transaction_id": range(1, len(sales) + 1),
    "sales_amount": sales
})

# Statistical anomaly detection using Z-score
mean = df["sales_amount"].mean()
std = df["sales_amount"].std()

df["z_score"] = (df["sales_amount"] - mean) / std
df["statistical_anomaly"] = df["z_score"].abs() > 3

# Isolation Forest detection
model = IsolationForest(
    contamination=0.03,
    random_state=42
)

df["isolation_prediction"] = model.fit_predict(
    df[["sales_amount"]]
)

df["isolation_anomaly"] = df["isolation_prediction"] == -1

# Combined anomaly result
df["anomaly_detected"] = (
    df["statistical_anomaly"] | df["isolation_anomaly"]
)

# Save dataset and results
df.to_csv(DATA_DIR / "retail_transactions.csv", index=False)
df.to_csv(OUTPUT_DIR / "anomaly_detection_results.csv", index=False)

# Summary
print("W10D3 ANOMALY DETECTION COMPLETED!")
print("Total transactions:", len(df))
print("Statistical anomalies:", df["statistical_anomaly"].sum())
print("Isolation Forest anomalies:", df["isolation_anomaly"].sum())
print("Combined anomalies:", df["anomaly_detected"].sum())

# Visualization
plt.figure(figsize=(12, 6))

normal = df[~df["anomaly_detected"]]
anomalous = df[df["anomaly_detected"]]

plt.scatter(
    normal["transaction_id"],
    normal["sales_amount"],
    label="Normal Transactions",
    alpha=0.6
)

plt.scatter(
    anomalous["transaction_id"],
    anomalous["sales_amount"],
    label="Detected Anomalies",
    marker="x",
    s=80
)

plt.title("Indian Retail Sales - Anomaly Detection")
plt.xlabel("Transaction ID")
plt.ylabel("Sales Amount (INR)")
plt.legend()
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "anomaly_detection.png")
plt.close()

print("CSV and visualization saved successfully!")
