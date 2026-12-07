\# W9D5: Tracked Data Analysis Experiment Pipeline



\## Objective

Build an end-to-end data analysis and machine learning experiment pipeline using Python and MLflow.



\## Dataset

\- Source: `week2\_day4/cleaned\_dataset.csv`

\- Total records: 120

\- Training records: 96

\- Testing records: 24

\- Target variable: `sales\_amount`



\## Tools and Technologies

\- Python

\- Pandas

\- Scikit-learn

\- MLflow

\- JSON and CSV



\## Implementation

1\. Loaded and validated the sales dataset.

2\. Prepared categorical and numerical features.

3\. Split the data into training and testing sets.

4\. Trained Linear Regression and Random Forest models.

5\. Evaluated models using MAE, RMSE and R².

6\. Tracked parameters, metrics and model artifacts using MLflow.

7\. Registered both models in the MLflow Model Registry.

8\. Selected the best model using the lowest MAE.

9\. Assigned the champion alias to the selected model.

10\. Generated comparison and pipeline summary reports.



\## Results



| Model | MAE | RMSE | R² |

|---|---:|---:|---:|

| Linear Regression | 2233.61 | 3675.18 | 0.9722 |

| Random Forest | 0.00 | 0.00 | 1.0000 |



Selected model: W9D5\_Sales\_RandomForest, Version 1.



Note: The perfect Random Forest metrics require further validation. They should not be treated as proof of production readiness.



\## Deliverables

\- `tracked\_da\_pipeline.py`

\- `experiment\_comparison.csv`

\- `pipeline\_summary.json`

\- MLflow experiment and registered models

\- Evidence screenshots



\## Learning Outcomes

Learned to build reproducible machine learning experiments, track model performance, register model versions and generate automated reports using MLflow.

