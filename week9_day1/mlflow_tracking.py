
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

# 3. Create MLflow experiment
mlflow.set_experiment("W9D1_Sales_Experiment_Tracking")

# 4. Define models
models = {
    "LinearRegression": LinearRegression(),
    "RandomForest": RandomForestRegressor(
        n_estimators=100,
        random_state=42
    )
}

# 5. Run and track experiments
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
        mlflow.log_param("n_estimators", 100 if model_name == "RandomForest" else "N/A")

        # Log evaluation metrics
        mlflow.log_metric("MAE", mae)
        mlflow.log_metric("RMSE", rmse)
        mlflow.log_metric("R2", r2)

        # Save model
        if model_name == "RandomForest":
            mlflow.sklearn.log_model(
                model,
                name="model",
                skops_trusted_types=["sklearn.tree._tree.Tree"]
            )
        else:
            mlflow.sklearn.log_model(
                model,
                name="model"
            )

        print("\nModel:", model_name)
        print("MAE:", round(mae, 2))
        print("RMSE:", round(rmse, 2))
        print("R2 Score:", round(r2, 4))

print("\n================================")
print("MLFLOW EXPERIMENTS COMPLETED!")
print("Two models tracked successfully.")
print("================================")
print("\nTo open MLflow dashboard, run: mlflow ui")
