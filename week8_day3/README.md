\# Week 8 Day 3 — PPT Report Export using python-pptx



\## Objective

Generate a professional seven-slide PowerPoint report from five business insights and actionable recommendations.



\## Implementation

Reused the tested W8D2 Groq narrative and PowerPoint generation modules to maintain consistency and avoid duplicating working code.



\## Features

\- Generate an executive summary from five data insights.

\- Create a title slide.

\- Create five individual insight slides.

\- Create a final business recommendations slide.

\- Export the presentation as a PowerPoint file.



\## Technologies

\- Python

\- python-pptx

\- Groq API

\- FastAPI

\- Pandas



\## Testing

Created `test\_ppt\_report.py` to verify:

\- PowerPoint generation.

\- Seven-slide structure.

\- Recommendation slide content.



All W8D3 tests passed successfully.



\## Reused Modules

\- `week8\_day2/business\_narrative.py`

\- `week8\_day2/ppt\_export.py`



\## Run Test

`python -m week8\_day3.test\_ppt\_report`



\## Result

Seven-slide PowerPoint report generated and validated successfully.

\## Implementation Notes

The W8D3 workflow builds on the tested W8D2 narrative and PowerPoint modules. This avoids duplicating working code while providing independent W8D3 validation and test evidence.

