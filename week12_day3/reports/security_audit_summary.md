# W12D3 — Security Audit on Data Platform

## Objective
Perform a basic security and data-integrity audit on the DuckDB analytics project and its sales dataset.

## Scope
- Sales CSV dataset
- Python analytics scripts
- Potential sensitive information
- Hardcoded credential patterns
- File accessibility and data quality

## Audit Results

| Security Check | Result |
|---|---|
| Dataset availability | PASS |
| Data integrity | PASS |
| Missing values | PASS |
| Duplicate records | PASS |
| PII column scan | PASS |
| Hardcoded secrets scan | PASS |
| File accessibility | PASS |

## Summary
- Total checks: 7
- Passed: 7
- Warnings: 0
- Failed: 0
- Dataset size: 100,000 rows and 8 columns

## Security Recommendations
1. Never store passwords, API keys or database credentials directly in source code.
2. Use environment variables or a secure secrets manager.
3. Apply role-based access control to production datasets.
4. Encrypt sensitive data at rest and in transit.
5. Maintain audit logs for data access and modifications.
6. Regularly scan dependencies for known vulnerabilities.
7. Restrict access to confidential files using least-privilege permissions.

## Limitations
This is a basic static and data-quality audit. It does not test network security, database permissions, encryption, dependency vulnerabilities or infrastructure access controls.

## Conclusion
The project passed all seven configured checks. No potential PII column names or hardcoded secrets were detected by the checks performed. Further security testing is recommended before production deployment.
