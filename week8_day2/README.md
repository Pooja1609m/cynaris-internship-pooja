\# Week 8 Day 2 — Business Recommendations: AI Narrative from Analytics



\## Overview

This project extends the CIA AI Data Analyst application to generate AI-powered business insights, an executive narrative, actionable recommendations, and a downloadable PowerPoint report from an uploaded CSV dataset.



\## Features

\- Upload and analyze CSV datasets.

\- Generate five business insights using Pandas.

\- Create an approximately 200-word executive narrative using Groq AI.

\- Generate five actionable business recommendations.

\- Export a seven-slide PowerPoint report using python-pptx.

\- Download the generated report through the API and frontend.



\## Technologies

\- Python

\- FastAPI

\- Pandas

\- Groq API

\- python-pptx

\- HTML, CSS and JavaScript



\## API Endpoints



\### Generate Business Recommendations

`POST /cia/business-recommendations`



Accepts a dataset ID and analysis question. Returns five insights, an executive narrative, five recommendations, and a PowerPoint download URL.



\### Download PowerPoint

`GET /cia/business-recommendations/{report\_id}/ppt`



Downloads the generated PowerPoint report.



\## Report Structure

1\. Title slide

2\. Business insight 1

3\. Business insight 2

4\. Business insight 3

5\. Business insight 4

6\. Business insight 5

7\. Business recommendations



\## Testing

\- Uploaded and analyzed a 120-row, 8-column sales dataset.

\- Generated five business insights and an AI executive narrative.

\- Generated five recommendations.

\- Downloaded and verified the seven-slide PowerPoint report.

\- Verified Python files using `py\_compile`.



\## Run the Backend

From the repository root:



`python -m uvicorn week7\_day5.cia\_api:app --reload`



Open `http://127.0.0.1:8000/docs` to access Swagger API documentation.



\## Output

Generated report: `business\_recommendations\_report\_w8d2.pptx`



\*\*Note:\*\* AI-generated recommendations are suggestions based on the analyzed dataset and should be reviewed before business implementation.

