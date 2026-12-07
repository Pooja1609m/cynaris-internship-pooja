

\# W9D3: A/B Test Tracking with MLflow



\## Objective

To simulate an A/B test and track experiment parameters and performance metrics using MLflow.



\## Dataset

\- Source: week2\_day4/cleaned\_dataset.csv

\- Records: 120

\- Control Group A: 60 records

\- Treatment Group B: 60 records



\## Implementation

1\. Loaded and inspected the sales dataset.

2\. Created two simulated experiment groups.

3\. Generated simulated conversion outcomes.

4\. Calculated conversion rates and average sales.

5\. Performed a statistical comparison using Welch's independent t-test.

6\. Logged experiment parameters and metrics in MLflow.

7\. Exported group-level results to ab\_test\_results.csv.



\## Results



| Metric | Group A | Group B |

|---|---:|---:|

| Users | 60 | 60 |

| Conversions | 25 | 36 |

| Conversion Rate | 41.67% | 60.00% |

| Average Sales | 46500 | 15000 |



\- Relative conversion-rate improvement: 44.00%

\- P-value: 0.0450

\- Significance threshold: 0.05

\- Simulated result: Statistically significant



\## MLflow Tracking

Experiment name: W9D3\_AB\_Test\_Tracking



Tracked metrics:

\- Group A and B conversion rates

\- Conversion-rate improvement

\- Average sales

\- T-statistic

\- P-value



\## Files

\- ab\_test\_tracking.py

\- ab\_test\_results.csv

\- README.md

\- cia\_work\_log.md

\- evidence/



\## Important Limitation

This is a simulated educational experiment. Conversion outcomes were randomly generated and do not represent actual customer behavior. The observed statistical significance should not be interpreted as evidence of a real business improvement.



