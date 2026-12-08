# W12D5 – AI Data Analyst Platform

## Project Overview
An interactive Streamlit application for exploring sales data and generating business insights.

## Features
1. CSV upload and dataset preview.
2. Sales, profit, and dataset KPIs.
3. Interactive category and numeric analysis charts.
4. Rule-based business insights using Pandas.
5. Data quality checks for missing values and duplicates.
6. Downloadable data quality report.

## Technologies
- Python
- Streamlit
- Pandas
- Matplotlib-compatible Streamlit charting

## How to Run
From the repository root:

python -m streamlit run week12_day5/app.py

## Key Design Decision
The assistant uses transparent, rule-based Pandas analysis rather than claiming to use a connected generative AI model.

## Limitations
The insight assistant supports a limited set of question patterns. A future version could integrate an LLM, SQL query generation, authentication, and more advanced data validation.

## Conclusion
This capstone combines data loading, analysis, visualisation, business insights, and reporting in one interactive application.
