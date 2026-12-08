
from pathlib import Path
import json

import mlflow
import mlflow.sklearn
import pandas as pd

from mlflow.tracking import MlflowClient
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


# 1. Project paths
DATA_PATH = Path("week2_day4/cleaned_dataset.csv")
OUTPUT_DIR = Path("week9_day5")
OUTPUT_DIR.mkdir(exist_ok=True)

# 2. Load and validate dataset
if not DATA_PATH.exists():
    raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

df = pd.read_csv(DATA_PATH)

required_columns = [
    "sale_date", "region", "category", "product",
    "quantity", "sales_amount"
]

missing = [col for col in required_columns if col not in df.columns]

if missing:
    raise ValueError(f"Missing required columns: {missing}")

df = df.dropna(subset=required_columns).copy()
df["sale_date"] = pd.to_datetime(df["sale_date"])
df["month"] = df["sale_date"].dt.month

if len(df) < 10:
    raise ValueError("Not enough valid rows to train and evaluate models.")

# 3. Prepare features and target
X = pd.get_dummies(
    df[["region", "category", "product", "quantity", "month"]],
    drop_first=True,
    dtype=int
)

y = df["sales_amount"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 4. Configure MLflow
mlflow.set_experiment("W9D5_Tracked_DA_Experiment_Pipeline")
client = MlflowClient()

models = {
    "LinearRegression": LinearRegression(),
    "RandomForest": RandomForestRegressor(
        n_estimators=100,
        random_state=42
    )
}

results = []

print("\nW9D5 TRACKED DATA ANALYSIS PIPELINE")
print("=" * 45)
print("Dataset rows:", len(df))
print("Training rows:", len(X_train))
print("Testing rows:", len(X_test))

# 5. Train, evaluate, track and register models
for model_name, model in models.items():

    with mlflow.start_run(run_name=f"W9D5_{model_name}"):

        model.fit(X_train, y_train)
        predictions = model.predict(X_test)

        mae = mean_absolute_error(y_test, predictions)
        rmse = mean_squared_error(y_test, predictions) ** 0.5
        r2 = r2_score(y_test, predictions)

        # Log parameters
        mlflow.log_param("model_name", model_name)
        mlflow.log_param("test_size", 0.2)
        mlflow.log_param("random_state", 42)
        mlflow.log_param("training_rows", len(X_train))
        mlflow.log_param("testing_rows", len(X_test))

        # Log metrics
        mlflow.log_metric("MAE", mae)
        mlflow.log_metric("RMSE", rmse)
        mlflow.log_metric("R2", r2)

        # Log model with trusted type for Random Forest
        if model_name == "RandomForest":
            model_info = mlflow.sklearn.log_model(
                model,
                name="model",
                input_example=X_train.head(5),
                skops_trusted_types=[
                    "sklearn.tree._tree.Tree"
                ]
            )
        else:
            model_info = mlflow.sklearn.log_model(
                model,
                name="model",
                input_example=X_train.head(5)
            )

        # Register model
        registered = mlflow.register_model(
            model_uri=model_info.model_uri,
            name=f"W9D5_Sales_{model_name}"
        )

        results.append({
            "model_name": model_name,
            "registered_name": registered.name,
            "version": int(registered.version),
            "MAE": mae,
            "RMSE": rmse,
            "R2": r2
        })

        print(f"\nModel: {model_name}")
        print(f"Registered: {registered.name}")
        print(f"Version: {registered.version}")
        print(f"MAE: {mae:.2f}")
        print(f"RMSE: {rmse:.2f}")
        print(f"R2: {r2:.4f}")

# 6. Compare model results
results_df = pd.DataFrame(results).sort_values(
    "MAE",
    ascending=True
)

comparison_path = OUTPUT_DIR / "experiment_comparison.csv"
results_df.to_csv(comparison_path, index=False)

# 7. Select best model using lowest MAE
best = results_df.iloc[0]

client.set_registered_model_alias(
    best["registered_name"],
    "champion",
    str(best["version"])
)

# 8. Generate pipeline summary
summary = {
    "experiment": "W9D5_Tracked_DA_Experiment_Pipeline",
    "dataset": str(DATA_PATH),
    "valid_rows": len(df),
    "training_rows": len(X_train),
    "testing_rows": len(X_test),
    "models_tracked": len(results_df),
    "selection_metric": "Lowest MAE",
    "best_model": best["registered_name"],
    "best_version": int(best["version"]),
    "best_MAE": float(best["MAE"]),
    "best_RMSE": float(best["RMSE"]),
    "best_R2": float(best["R2"]),
    "note": "Model performance requires further validation before production use."
}

summary_path = OUTPUT_DIR / "pipeline_summary.json"

with open(summary_path, "w", encoding="utf-8") as file:
    json.dump(summary, file, indent=4)

# 9. Display final results
print("\n" + "=" * 45)
print("W9D5 PIPELINE COMPLETED SUCCESSFULLY!")
print("Models tracked:", len(results_df))
print("Best model:", best["registered_name"])
print("Best version:", best["version"])
print("Comparison report:", comparison_path)
print("Pipeline summary:", summary_path)
print("=" * 45)
