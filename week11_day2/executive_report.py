
from pathlib import Path
import pandas as pd
import plotly.express as px
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "week2_day4" / "cleaned_dataset.csv"
OUTPUT_DIR = Path(__file__).resolve().parent / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_FILE)
df["sale_date"] = pd.to_datetime(df["sale_date"])
df["month"] = df["sale_date"].dt.to_period("M").astype(str)

# Calculate KPIs
total_sales = df["sales_amount"].sum()
total_profit = df["profit"].sum()
total_transactions = len(df)
avg_sales = df["sales_amount"].mean()

category_sales = (
    df.groupby("category", as_index=False)["sales_amount"]
    .sum()
    .sort_values("sales_amount", ascending=False)
)

monthly_sales = (
    df.groupby("month", as_index=False)["sales_amount"]
    .sum()
)

best_category = category_sales.iloc[0]["category"]
best_month = monthly_sales.loc[
    monthly_sales["sales_amount"].idxmax(), "month"
]

# Create Plotly charts
fig_category = px.bar(
    category_sales,
    x="category",
    y="sales_amount",
    title="Sales Performance by Category",
    labels={"category": "Category", "sales_amount": "Total Sales"}
)
fig_category.write_image(str(OUTPUT_DIR / "category_sales.png"))

fig_monthly = px.line(
    monthly_sales,
    x="month",
    y="sales_amount",
    markers=True,
    title="Monthly Sales Trend",
    labels={"month": "Month", "sales_amount": "Total Sales"}
)
fig_monthly.write_image(str(OUTPUT_DIR / "monthly_sales.png"))

# Create PowerPoint
prs = Presentation()

def add_title(slide, title, subtitle=None):
    slide.shapes.title.text = title
    slide.shapes.title.text_frame.paragraphs[0].font.size = Pt(28)
    if subtitle:
        box = slide.shapes.add_textbox(
            Inches(0.7), Inches(1.15), Inches(8.5), Inches(0.5)
        )
        box.text_frame.text = subtitle

# Slide 1: Executive summary
slide = prs.slides.add_slide(prs.slide_layouts[0])
add_title(slide, "Sales Performance – Executive Report",
          "Week 11 | Data Analytics Business Review")

content = slide.placeholders[1]
content.text = (
    f"Total Sales: {total_sales:,.0f}\n"
    f"Total Profit: {total_profit:,.0f}\n"
    f"Transactions: {total_transactions}\n"
    f"Average Sales per Transaction: {avg_sales:,.2f}"
)

# Slide 2: Category performance
slide = prs.slides.add_slide(prs.slide_layouts[5])
add_title(slide, "Category Performance")
slide.shapes.add_picture(
    str(OUTPUT_DIR / "category_sales.png"),
    Inches(0.8), Inches(1.5), width=Inches(8.2)
)

# Slide 3: Monthly trend
slide = prs.slides.add_slide(prs.slide_layouts[5])
add_title(slide, "Monthly Sales Trend")
slide.shapes.add_picture(
    str(OUTPUT_DIR / "monthly_sales.png"),
    Inches(0.8), Inches(1.5), width=Inches(8.2)
)

# Slide 4: Insights and recommendations
slide = prs.slides.add_slide(prs.slide_layouts[5])
add_title(slide, "Business Insights & Recommendations")

text = (
    f"KEY INSIGHTS\n"
    f"• Top category: {best_category}\n"
    f"• Highest-sales month: {best_month}\n\n"
    f"RECOMMENDATIONS\n"
    f"• Maintain strengths in the best-performing category.\n"
    f"• Investigate low-performing categories.\n"
    f"• Use monthly trends for inventory and promotion planning.\n"
    f"• Track profit as well as revenue."
)

box = slide.shapes.add_textbox(
    Inches(0.8), Inches(1.5), Inches(8.5), Inches(4.5)
)
box.text_frame.text = text
for paragraph in box.text_frame.paragraphs:
    paragraph.font.size = Pt(20)

# Save PowerPoint
ppt_path = OUTPUT_DIR / "sales_executive_report.pptx"
prs.save(ppt_path)

# Save KPI summary
kpis = pd.DataFrame({
    "Metric": [
        "Total Sales", "Total Profit",
        "Transactions", "Average Sales"
    ],
    "Value": [
        total_sales, total_profit,
        total_transactions, avg_sales
    ]
})
kpis.to_csv(OUTPUT_DIR / "executive_kpis.csv", index=False)

print("Executive report created successfully!")
print(f"Total Sales: {total_sales:,.2f}")
print(f"Total Profit: {total_profit:,.2f}")
print(f"Top Category: {best_category}")
print(f"Highest Sales Month: {best_month}")
print(f"PowerPoint saved: {ppt_path}")
