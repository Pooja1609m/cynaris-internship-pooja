import re
import json
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DATA_FILE = ROOT / "week12_day2" / "data" / "sales_100k.csv"
OUTPUT = ROOT / "week12_day3" / "reports"
OUTPUT.mkdir(parents=True, exist_ok=True)

findings = []

def add(category, severity, status, details):
    findings.append({
        "category": category,
        "severity": severity,
        "status": status,
        "details": details
    })

# 1. Check data file availability and accessibility
if DATA_FILE.exists():
    add("File access", "Low", "PASS", "Sales CSV exists.")
    try:
        df = pd.read_csv(DATA_FILE)
        add("Data integrity", "Low", "PASS",
            f"Successfully loaded {len(df)} rows and {len(df.columns)} columns.")

        # 2. Check missing values
        missing = int(df.isnull().sum().sum())
        add("Missing values", "Medium",
            "PASS" if missing == 0 else "WARNING",
            f"Total missing values: {missing}")

        # 3. Check duplicate records
        duplicates = int(df.duplicated().sum())
        add("Duplicate records", "Medium",
            "PASS" if duplicates == 0 else "WARNING",
            f"Duplicate rows: {duplicates}")

        # 4. Check sensitive column names
        pii_terms = ["email", "phone", "address", "password",
                     "ssn", "aadhaar", "pan", "date_of_birth"]
        sensitive = [c for c in df.columns
                     if any(term in c.lower() for term in pii_terms)]

        add("PII column scan", "High",
            "WARNING" if sensitive else "PASS",
            f"Potential sensitive columns: {sensitive if sensitive else 'None found'}")

    except Exception as exc:
        add("Data integrity", "High", "FAIL",
            f"Could not read CSV: {type(exc).__name__}")
else:
    add("File access", "High", "FAIL", "Sales CSV is missing.")

# 5. Scan project Python scripts for possible hardcoded secrets
secret_patterns = [
    re.compile(r'AKIA[0-9A-Z]{16}'),
    re.compile(r'(?i)(api_key|secret_key|password)\s*=\s*["\'][^"\']{8,}["\']')
]

scan_files = [
    ROOT / "week12_day2" / "duckdb_analytics.py",
    ROOT / "week12_day2" / "benchmark.py"
]

secret_count = 0
for file in scan_files:
    if file.exists():
        content = file.read_text(encoding="utf-8", errors="ignore")
        for pattern in secret_patterns:
            secret_count += len(pattern.findall(content))

add("Hardcoded secrets scan", "High",
    "WARNING" if secret_count else "PASS",
    f"Potential hardcoded secrets found: {secret_count}. Values are not displayed.")

# 6. Check file readability
readable = DATA_FILE.exists() and DATA_FILE.is_file()
add("File accessibility", "Low",
    "PASS" if readable else "FAIL",
    "Dataset is a readable regular file." if readable else "Dataset is not accessible.")

# Save findings
report = pd.DataFrame(findings)
report.to_csv(OUTPUT / "security_audit_findings.csv", index=False)

summary = {
    "audit": "W12D3 Security Audit on Data Platform",
    "dataset": str(DATA_FILE.relative_to(ROOT)),
    "total_checks": len(findings),
    "passed": sum(x["status"] == "PASS" for x in findings),
    "warnings": sum(x["status"] == "WARNING" for x in findings),
    "failed": sum(x["status"] == "FAIL" for x in findings),
    "findings": findings
}

(OUTPUT / "security_audit_report.json").write_text(
    json.dumps(summary, indent=4), encoding="utf-8"
)

print("\n===== DATA PLATFORM SECURITY AUDIT =====")
for item in findings:
    print(f"{item['status']} | {item['category']} | {item['details']}")

print("\nTotal checks:", summary["total_checks"])
print("Passed:", summary["passed"])
print("Warnings:", summary["warnings"])
print("Failed:", summary["failed"])
print("\nSecurity audit completed.")
