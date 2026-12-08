

\# W9D1 - MLflow Tracking: Log DA Experiments



\## Objective

To understand MLflow experiment tracking by training machine learning models and recording their parameters, metrics and model artifacts.



\## Dataset

\- Source: week2\_day4/cleaned\_dataset.csv

\- Records: 120

\- Target variable: sales\_amount

\- Features: region, category, product, quantity and month.



\## Tools Used

\- Python

\- Pandas

\- Scikit-learn

\- MLflow



\## Implementation

1\. Loaded and inspected the sales dataset.

2\. Prepared features using Pandas and one-hot encoding.

3\. Split data into training and testing sets.

4\. Trained Linear Regression and Random Forest models.

5\. Evaluated models using MAE, RMSE and R2.

6\. Logged parameters, metrics and model artifacts using MLflow.



\## Experiment Results



| Model | MAE | RMSE | R2 |

|---|---:|---:|---:|

| Linear Regression | 2233.61 | 3675.18 | 0.9722 |

| Random Forest | 0.00 | 0.00 | 1.0000 |



\## Key Learning

MLflow helps track experiments, compare model performance and maintain reproducibility.



The perfect Random Forest score should be investigated further using different data splits and cross-validation before real-world use.



\## How to Run



```bash

python week9\_day1/mlflow\_tracking.py

```



To view the MLflow dashboard:



```bash

mlflow ui

```



Open http://127.0.0.1:5000



\## Conclusion

Successfully implemented MLflow tracking for two regression experiments and logged their parameters, evaluation metrics and model artifacts.



