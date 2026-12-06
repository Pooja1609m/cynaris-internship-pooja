# W7D1 - PandasAI vs Manual Pandas Comparison

## Objective

Compare AI-generated answers from PandasAI with manually calculated Pandas results using a sales dataset.

## Dataset

- File: sales_data.csv
- Records: 120
- Columns: 8
- Regions: Karnataka, Kerala, Tamil Nadu

## Comparison Results

| Question             | Manual Pandas Answer | PandasAI Result  | Status       |
| -------------------- | -------------------: | ---------------- | ------------ |
| Total sales amount   |            3690000.0 | 3690000.0        | Correct      |
| Total profit         |             576000.0 | Invalid response | Needs Review |
| Highest sales region |            Karnataka | Karnataka        | Correct      |

## Findings

- PandasAI correctly calculated total sales.
- PandasAI correctly identified Karnataka as the highest-sales region.
- PandasAI returned a malformed response for total profit.
- Manual Pandas calculations provided reliable verification.

## Error Handling

- Added exception handling for failed queries.
- Invalid PandasAI responses are identified.
- Errors are recorded in logs/pandasai_errors.log.
- Query results are saved in outputs/pandasai_query_results.csv.

## Conclusion

PandasAI makes data analysis easier through natural-language queries. However, AI-generated results must be validated using manual Pandas calculations, especially before making business decisions.
