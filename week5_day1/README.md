# Week 5 - Day 1: PandasAI Natural Language Analysis

## Objective

Explore data using natural-language questions with PandasAI and compare its results with manual Pandas operations.

## Dataset

- File: `cleaned_dataset.csv`
- Location: `../week2_day4/cleaned_dataset.csv`
- Records: 120
- Columns: 8
- Data includes sales, regions, products, categories, quantities and profits.

## Tools Used

- Python
- Pandas
- PandasAI
- Ollama (Llama 3.2)
- VS Code

## Implementation

- Loaded and inspected the sales dataset.
- Configured PandasAI with a local LLM.
- Executed 10 natural-language queries.
- Compared three questions with manual Pandas calculations.
- Added exception handling and error logging.

## How to Run

Activate the virtual environment and execute:

```powershell
python week5_day1/pandasai_analysis.py
```

## Output Files

- `outputs/pandasai_results.txt`
- `outputs/manual_pandas_results.txt`
- `comparison.md`
- `error_log.txt`

## Conclusion

PandasAI makes data exploration easier through natural-language questions. Manual Pandas calculations provide a reproducible way to verify AI-generated results.
