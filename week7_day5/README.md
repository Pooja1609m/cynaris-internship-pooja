\# Week 7 Day 5 – CIA AI Data Analyst



\## Project Overview

Built an AI-powered data analyst feature that allows users to upload CSV datasets, ask questions in natural language, and view analytical results and charts.



\## Technologies

\- Python and Pandas

\- FastAPI

\- PandasAI

\- Ollama (Qwen 2.5:3B)

\- Plotly

\- Chart.js

\- HTML, CSS and JavaScript



\## Features

1\. CSV dataset upload and preview.

2\. Natural-language data analysis.

3\. Pandas-based analytical summaries.

4\. AI-powered analysis using PandasAI and Ollama.

5\. Interactive charts using Chart.js.

6\. Plotly chart-data generation.



\## Dataset

\- File: `day5\_sales.csv`

\- Rows: 120

\- Columns: 8



\## Verification

\- CSV upload: Passed

\- Frontend integration: Passed

\- Profit-by-region analysis: Passed

\- Profit-by-region chart: Passed

\- Additional four query tests: Pending verification



\## How to Run



Start the backend:



`python -m uvicorn week7\_day5.cia\_api:app --reload`



Start the frontend in another terminal:



`cd week7\_day5/frontend`



`python -m http.server 5500`



Open `http://127.0.0.1:5500`.



\## Current Status

Core backend and frontend implementation committed. Additional query testing and review documentation remain pending.

