

\# W10D1: Time Series Analysis — Trends, Seasonality and ARIMA



\## Objective

Analyze historical sales data to understand trends, explore seasonality, and generate future sales forecasts using ARIMA.



\## Dataset

\- Source: `week2\_day4/cleaned\_dataset.csv`

\- Monthly sales observations: 4

\- Analysis period: January–April 2026



\## Tools and Libraries

\- Python

\- Pandas

\- Matplotlib

\- Statsmodels

\- ARIMA



\## Analysis Performed

1\. Loaded and inspected the sales dataset.

2\. Aggregated sales by month.

3\. Calculated a 3-month moving average to identify trends.

4\. Performed additive seasonal decomposition with a 2-month period.

5\. Trained an ARIMA(1,1,1) model.

6\. Forecast sales for the next three months.

7\. Saved CSV reports, model summary and visualizations.



\## Forecast Results



| Month | Forecast Sales |

|---|---:|

| May 2026 | 1,104,592 |

| June 2026 | 767,291 |

| July 2026 | 1,063,116 |



\## Deliverables

\- `time\_series\_analysis.py`

\- `monthly\_sales.csv`

\- `arima\_forecast.csv`

\- `arima\_model\_summary.txt`

\- `evidence/01\_sales\_trend.png`

\- `evidence/02\_seasonality\_decomposition.png`

\- `evidence/03\_arima\_forecast.png`



\## Limitation

The dataset contains only four monthly observations. Therefore, seasonal patterns and ARIMA forecasts are illustrative and should not be treated as reliable business predictions. More historical data is required for robust forecasting.



\## Learning Outcomes

\- Understanding time series trends.

\- Exploring seasonal decomposition.

\- Applying ARIMA forecasting.

\- Visualizing historical and forecasted sales.



