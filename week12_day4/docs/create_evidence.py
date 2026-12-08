from pathlib import Path
import matplotlib.pyplot as plt

base = Path(__file__).resolve().parent.parent
output = base / "evidence" / "final_workflow_evidence.png"

steps = [
    "Data Collection and Inspection",
    "Data Cleaning and Validation",
    "Exploratory and Statistical Analysis",
    "Dashboards and KPI Reporting",
    "Sales Forecasting",
    "DuckDB Query Optimisation",
    "Security Audit",
    "Final Documentation and Demo"
]

fig, ax = plt.subplots(figsize=(12, 7))
ax.axis("off")

for i, step in enumerate(steps):
    y = 0.92 - i * 0.12
    ax.text(
        0.5, y, f"{i + 1}. {step}",
        ha="center", va="center", fontsize=12,
        bbox=dict(boxstyle="round,pad=0.6", facecolor="white", edgecolor="black")
    )
    if i < len(steps) - 1:
        ax.annotate(
            "", xy=(0.5, y - 0.075), xytext=(0.5, y - 0.045),
            arrowprops=dict(arrowstyle="->", linewidth=1.2)
        )

ax.set_title("Cynaris Data Analyst Internship - End-to-End Workflow", fontsize=15, pad=20)
plt.tight_layout()
plt.savefig(output, dpi=160, bbox_inches="tight")
plt.close()

print("Evidence saved:", output)
