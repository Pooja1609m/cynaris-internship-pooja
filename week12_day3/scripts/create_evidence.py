from pathlib import Path
import json
import matplotlib.pyplot as plt

base = Path(__file__).resolve().parent.parent
report_path = base / "reports" / "security_audit_report.json"

data = json.loads(report_path.read_text(encoding="utf-8"))

labels = ["Passed", "Warnings", "Failed"]
values = [data["passed"], data["warnings"], data["failed"]]

plt.figure(figsize=(8, 5))
plt.bar(labels, values)
plt.title("W12D3 Data Platform Security Audit")
plt.ylabel("Number of Checks")
plt.ylim(0, max(values + [1]) + 2)

for i, value in enumerate(values):
    plt.text(i, value + 0.1, str(value), ha="center")

plt.tight_layout()
output = base / "evidence" / "security_audit_evidence.png"
plt.savefig(output, dpi=150)
plt.close()

print("Evidence saved:", output)
