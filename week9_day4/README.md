

\# W9D4: MLflow Dashboard — Compare Model Versions



\## Objective

Compare registered MLflow model versions using evaluation metrics.



\## Tools

\- Python

\- MLflow

\- Pandas

\- Scikit-learn



\## Registered Models

\- Sales\_LinearRegression

\- Sales\_RandomForest



\## Implementation

1\. Connected to the existing MLflow model registry.

2\. Retrieved all registered model versions.

3\. Extracted MAE, RMSE and R2 from MLflow runs.

4\. Compared model versions using MAE.

5\. Exported the comparison into a CSV report.



\## Results

\- Total registered versions: 5

\- RandomForest versions: 2

\- LinearRegression versions: 3

\- Lowest MAE: 0.00

\- Selected version by MAE: Sales\_RandomForest version 2



\## Output

model\_version\_comparison.csv



\## Important Observation

RandomForest achieved perfect evaluation metrics in the existing experiment. This requires additional validation to investigate possible overfitting or data leakage before production deployment.



\## Learning Outcome

Learned how to retrieve registered model versions, compare evaluation metrics, and use MLflow tracking information for model selection.



