
import mlflow
from mlflow.tracking import MlflowClient
import pandas as pd
from pathlib import Path

client = MlflowClient()

MODEL_NAMES = [
    "Sales_LinearRegression",
    "Sales_RandomForest"
]

comparison = []

print("\nW9D4: MLflow MODEL VERSION COMPARISON")

for model_name in MODEL_NAMES:
    versions = client.search_model_versions(
        f"name='{model_name}'"
    )

    for version in versions:
        run = client.get_run(version.run_id)
        metrics = run.data.metrics

        comparison.append({
            "model_name": model_name,
            "version": int(version.version),
            "run_id": version.run_id,
            "stage": version.current_stage,
            "MAE": metrics.get("MAE"),
            "RMSE": metrics.get("RMSE"),
            "R2": metrics.get("R2"),
            "status": version.status
        })

if not comparison:
    raise RuntimeError("No registered model versions found.")

df = pd.DataFrame(comparison)

df = df.sort_values(
    by="MAE",
    ascending=True,
    na_position="last"
)

output_path = Path("week9_day4/model_version_comparison.csv")
df.to_csv(output_path, index=False)

print("\nALL REGISTERED MODEL VERSIONS")
print(df.to_string(index=False))

valid_models = df.dropna(subset=["MAE"])

if not valid_models.empty:
    best = valid_models.iloc[0]

    print("\nBEST MODEL VERSION")
    print("Model:", best["model_name"])
    print("Version:", best["version"])
    print("MAE:", best["MAE"])
    print("RMSE:", best["RMSE"])
    print("R2:", best["R2"])
    print("\nSelection criterion: Lowest MAE")
else:
    print("\nNo valid metrics found. Check MLflow tracking storage.")

print("\nComparison report saved:", output_path)
print("\nW9D4 COMPARISON COMPLETED SUCCESSFULLY!")
