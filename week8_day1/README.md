\# W8D1 – Executive Summary Generation



\## Project Overview

This project extends the CIA AI Data Analyst application with AI-powered executive summary generation and automated PowerPoint reporting.



\## Features

\- CSV dataset upload.

\- Exploratory data analysis.

\- Generation of five data insights using Pandas.

\- Approximately 200-word executive summary using Groq AI.

\- Automated PowerPoint report generation.

\- Seven-slide PowerPoint export.

\- Downloadable executive report.



\## Technologies Used

\- Python

\- Pandas

\- FastAPI

\- Groq API

\- Python-pptx

\- Plotly

\- HTML, CSS and JavaScript



\## Workflow

1\. Upload a CSV dataset.

2\. Analyze the dataset.

3\. Generate five factual data insights.

4\. Send insights to Groq for executive summary generation.

5\. Generate a seven-slide PowerPoint.

6\. Download the report.



\## API Endpoints

\- `POST /cia/executive-summary` – Generates executive summary and PowerPoint.

\- `GET /cia/executive-summary/{report\_id}/ppt` – Downloads the PowerPoint.



\## Testing

Run:



`python -m unittest week8\_day1.test\_w8d1 -v`



Result: 2 tests passed successfully.



\## Output

The generated PowerPoint contains:

\- Title slide

\- Five data insight slides

\- Recommendations slide



\## Security

The Groq API key is configured through an environment variable and should never be committed to GitHub.



\## Status

W8D1 implementation and automated tests completed.



