
import mlflow
import mlflow.sklearn
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# 1. Load dataset
DATA_PATH = "week2_day4/cleaned_dataset.csv"
df = pd.read_csv(DATA_PATH)

# 2. Prepare data
df["sale_date"] = pd.to_datetime(df["sale_date"])
df["month"] = df["sale_date"].dt.month

X = pd.get_dummies(
    df[["region", "category", "product", "quantity", "month"]],
    drop_first=True
)

y = df["sales_amount"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 3. Configure MLflow
mlflow.set_experiment("W9D2_Model_Registry")

# 4. Define models
models = {
    "LinearRegression": LinearRegression(),
    "RandomForest": RandomForestRegressor(
        n_estimators=100,
        random_state=42
    )
}

registered_models = []

# 5. Train, evaluate and register models
for model_name, model in models.items():

    with mlflow.start_run(run_name=model_name):

        model.fit(X_train, y_train)
        predictions = model.predict(X_test)

        mae = mean_absolute_error(y_test, predictions)
        rmse = mean_squared_error(y_test, predictions) ** 0.5
        r2 = r2_score(y_test, predictions)

        # Log parameters
        mlflow.log_param("model_name", model_name)
        mlflow.log_param("test_size", 0.2)
        mlflow.log_param("random_state", 42)

        if model_name == "RandomForest":
            mlflow.log_param("n_estimators", 100)

        # Log evaluation metrics
        mlflow.log_metric("MAE", mae)
        mlflow.log_metric("RMSE", rmse)
        mlflow.log_metric("R2", r2)

        # Log model with appropriate security setting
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
        registered_model = mlflow.register_model(
            model_uri=model_info.model_uri,
            name=f"Sales_{model_name}"
        )

        registered_models.append({
            "name": f"Sales_{model_name}",
            "version": registered_model.version,
            "mae": mae,
            "rmse": rmse,
            "r2": r2
        })

        print("\nModel:", model_name)
        print("Registered:", registered_model.name)
        print("Version:", registered_model.version)
        print("MAE:", round(mae, 2))
        print("RMSE:", round(rmse, 2))
        print("R2:", round(r2, 4))

# 6. Select best model based on lowest MAE
best_model = min(
    registered_models,
    key=lambda item: item["mae"]
)

client = mlflow.MlflowClient()

# 7. Assign champion alias
client.set_registered_model_alias(
    best_model["name"],
    "champion",
    str(best_model["version"])
)

# 8. Save registry summary
summary = pd.DataFrame(registered_models)

summary.to_csv(
    "week9_day2/registry_summary.csv",
    index=False
)

print("\n====================================")
print("W9D2 MODEL REGISTRY COMPLETED!")
print("====================================")
print("\nRegistered models:", len(registered_models))
print("Best model:", best_model["name"])
print("Champion version:", best_model["version"])
print("Selection metric: Lowest MAE")
print("Summary saved: week9_day2/registry_summary.csv")
