# Cynaris Internship



\---



\# Week 8 Day 4 – Production Deployment \& API Documentation



\## Project Overview

CIA AI Data Analyst is a full-stack data analytics application that provides automated data analysis, AI-powered business insights, visualizations and executive report generation.



\## Features

\- CSV dataset upload and processing

\- Interactive data analysis

\- AI-powered business recommendations using Groq

\- PandasAI natural-language data queries

\- Plotly visualizations

\- Executive PowerPoint report generation

\- Business narrative and report generation



\## Technology Stack

\- Python 3.12

\- FastAPI

\- Pandas

\- PandasAI

\- Groq API

\- Ollama (Qwen 2.5:3B)

\- Plotly

\- Streamlit / JavaScript frontend (as applicable)



\## Local Setup



1\. Clone the repository.

2\. Create and activate a virtual environment.

3\. Install dependencies:



&#x20;  pip install -r requirements.txt



4\. Configure GROQ\_API\_KEY as an environment variable.

5\. Start the API:



&#x20;  uvicorn week7\_day5.cia\_api:app --reload



6\. Open API documentation:



&#x20;  http://127.0.0.1:8000/docs



\## Deployment Configuration

\- Procfile added for application startup.

\- Runtime configured for Python 3.12.

\- Environment variables used for API credentials.



\## API Documentation

FastAPI provides interactive Swagger documentation at /docs.



\## Known Limitations

\- PandasAI currently uses a locally hosted Ollama service.

\- Ollama must be separately configured for cloud deployment.

\- Uploaded datasets and in-memory dataset sessions may not persist across restarts.

\- Production deployment requires environment variables and persistent storage configuration.



\## Deployment Status

Deployment configuration prepared. Live deployment URL will be added after successful cloud deployment.



\## Week 8 Day 4 Deliverables

\- Production configuration

\- API documentation

\- README updates

\- Deployment readiness checks



\---



\# Week 8 Day 5 – AI Data Platform: Full Demo \& Documentation



\## Project Overview

CIA AI Data Analyst is a full-stack AI-powered data analytics platform that helps users upload datasets, perform analysis, generate business insights, visualize data, and create executive reports.



\## Key Features

\- CSV upload and dataset processing

\- Automated data analysis

\- AI-powered business insights using Groq

\- Natural-language queries using PandasAI

\- Interactive Plotly charts

\- Executive PowerPoint report generation

\- Business recommendations and narratives

\- API integration using FastAPI



\## Technology Stack

\- Python

\- FastAPI

\- Pandas

\- PandasAI

\- Groq AI

\- Plotly

\- Streamlit / HTML frontend

\- Git and GitHub



\## Local Setup

1\. Clone the repository.

2\. Install dependencies:



&#x20;  `pip install -r requirements.txt`



3\. Configure the required environment variables in `.env`.

4\. Start the application using the project's configured startup command.



\## Deployment

Deployment platform: Railway / Render



Live URL: Add deployment URL after successful deployment.



\## Testing and Evidence

Application testing and screenshots are maintained in the Week 8 project evidence files.



\## Known Limitations

\- AI responses depend on API availability.

\- Large datasets may require additional processing time.

\- Deployment requires valid API credentials.

\- Forecasts and AI recommendations should be validated before business decisions.



\## Future Improvements

\- Improve authentication and security.

\- Optimize large dataset processing.

\- Add more interactive visualizations.

\- Improve deployment monitoring.



