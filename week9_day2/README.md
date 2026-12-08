\# W9D2 – MLflow Model Registry for Analyst Models



\## Objective

Implement an MLflow Model Registry to train, evaluate, register, and manage machine learning models for sales prediction.



\## Tools and Technologies

\- Python

\- Pandas

\- Scikit-learn

\- MLflow

\- PowerShell

\- Git and GitHub



\## Dataset

Used the cleaned sales dataset from `week2\_day4/cleaned\_dataset.csv`.



\## Implementation

1\. Loaded and prepared the sales dataset.

2\. Created features using region, category, product, quantity, and month.

3\. Trained Linear Regression and Random Forest models.

4\. Evaluated models using MAE, RMSE, and R².

5\. Logged parameters and metrics in MLflow.

6\. Registered both models in the MLflow Model Registry.

7\. Assigned the `champion` alias to the model with the lowest MAE.

8\. Exported model registry details to `registry\_summary.csv`.



\## Model Results



| Model | Version | MAE | RMSE | R² |

|---|---:|---:|---:|---:|

| Linear Regression | 2 | 2233.61 | 3675.18 | 0.9722 |

| Random Forest | 1 | 0.00 | 0.00 | 1.0000 |



\*\*Selected Champion:\*\* Sales\_RandomForest (Version 1)



The perfect Random Forest score requires further validation using unseen data and cross-validation before production deployment.



\## Deliverables

\- `model\_registry.py` – Model training and registration script.

\- `registry\_summary.csv` – Registered model comparison.

\- `README.md` – Project documentation.



\## How to Run



```bash

python week9\_day2/model\_registry.py

```



To view the MLflow interface:



```bash

mlflow ui

```



Open `http://127.0.0.1:5000` in a browser.



\## Learning Outcomes

\- Understood MLflow Model Registry.

\- Learned model version management.

\- Registered multiple machine learning models.

\- Compared model performance.

\- Used model aliases for champion model selection.



