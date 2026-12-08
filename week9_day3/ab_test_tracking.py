
import pandas as pd
import numpy as np
import mlflow
import mlflow.sklearn
from scipy import stats
from pathlib import Path

# Load the existing sales dataset
DATA_PATH = Path("week2_day4/cleaned_dataset.csv")
df = pd.read_csv(DATA_PATH)

# Create two simulated experiment groups
# Group A represents the existing strategy.
# Group B represents a new strategy with a simulated improvement.
np.random.seed(42)

df["group"] = np.where(np.arange(len(df)) % 2 == 0, "A", "B")

df["conversion"] = np.where(
    df["group"] == "A",
    np.random.binomial(1, 0.45, len(df)),
    np.random.binomial(1, 0.55, len(df))
)

# Calculate group metrics
group_metrics = df.groupby("group").agg(
    users=("conversion", "count"),
    conversions=("conversion", "sum"),
    conversion_rate=("conversion", "mean"),
    average_sales=("sales_amount", "mean")
).reset_index()

group_a = df[df["group"] == "A"]["conversion"]
group_b = df[df["group"] == "B"]["conversion"]

# Two-proportion comparison using a two-sided independent t-test
t_stat, p_value = stats.ttest_ind(group_a, group_b, equal_var=False)

rate_a = group_a.mean()
rate_b = group_b.mean()
improvement = ((rate_b - rate_a) / rate_a) * 100 if rate_a else 0

# Track the A/B experiment in MLflow
mlflow.set_experiment("W9D3_AB_Test_Tracking")

with mlflow.start_run(run_name="Sales_AB_Test"):
    mlflow.log_param("control_group", "A")
    mlflow.log_param("treatment_group", "B")
    mlflow.log_param("dataset", str(DATA_PATH))
    mlflow.log_param("test_method", "Welch independent t-test")

    mlflow.log_metric("group_a_conversion_rate", float(rate_a))
    mlflow.log_metric("group_b_conversion_rate", float(rate_b))
    mlflow.log_metric("conversion_rate_improvement_percent", float(improvement))
    mlflow.log_metric("t_statistic", float(t_stat))
    mlflow.log_metric("p_value", float(p_value))

    mlflow.log_metric("group_a_average_sales", float(
        df[df["group"] == "A"]["sales_amount"].mean()
    ))
    mlflow.log_metric("group_b_average_sales", float(
        df[df["group"] == "B"]["sales_amount"].mean()
    ))

    result = "Statistically significant" if p_value < 0.05 else "Not statistically significant"
    mlflow.log_param("experiment_result", result)

# Save results
Path("week9_day3").mkdir(exist_ok=True)
group_metrics.to_csv("week9_day3/ab_test_results.csv", index=False)

print("\nW9D3 A/B TEST RESULTS")
print(group_metrics.to_string(index=False))
print(f"\nConversion improvement (B vs A): {improvement:.2f}%")
print(f"P-value: {p_value:.4f}")
print(f"Conclusion: {result}")
print("\nMLflow experiment: W9D3_AB_Test_Tracking")
print("Results saved to week9_day3/ab_test_results.csv")
