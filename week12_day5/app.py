from pathlib import Path
import streamlit as st
import pandas as pd

st.set_page_config(page_title="AI Data Analyst Platform", page_icon="📊", layout="wide")

st.title("AI Data Analyst Platform")
st.caption("Cynaris 3M Capstone | Interactive Sales Analytics Demo")

DEFAULT_FILE = Path("week12_day2/data/sales_100k.csv")

@st.cache_data
def load_data(file_path):
    return pd.read_csv(file_path)

uploaded = st.sidebar.file_uploader("Upload a CSV dataset", type=["csv"])

if uploaded:
    df = pd.read_csv(uploaded)
elif DEFAULT_FILE.exists():
    df = load_data(str(DEFAULT_FILE))
else:
    st.error("Dataset not found. Please upload a CSV file.")
    st.stop()

df.columns = df.columns.str.strip()
numeric_cols = df.select_dtypes(include="number").columns.tolist()
categorical_cols = df.select_dtypes(include=["object", "category"]).columns.tolist()

st.sidebar.success(f"Loaded {len(df):,} records")
st.sidebar.write(f"Columns: {len(df.columns)}")

st.header("1. Dataset Overview")
c1, c2, c3 = st.columns(3)
c1.metric("Total Records", f"{len(df):,}")
c2.metric("Total Columns", len(df.columns))
c3.metric("Missing Values", f"{int(df.isna().sum().sum()):,}")

st.dataframe(df.head(100), use_container_width=True)

st.header("2. Business KPI Analysis")

sales_col = next((c for c in numeric_cols if c.lower() in ["sales", "sales_amount", "revenue", "total_sales"]), None)
profit_col = next((c for c in numeric_cols if c.lower() in ["profit", "profit_amount", "total_profit"]), None)

k1, k2, k3 = st.columns(3)
k1.metric("Total Sales", f"{df[sales_col].sum():,.2f}" if sales_col else "Not detected")
k2.metric("Total Profit", f"{df[profit_col].sum():,.2f}" if profit_col else "Not detected")
k3.metric("Numeric Fields", len(numeric_cols))

st.header("3. Interactive Analysis")

if categorical_cols and numeric_cols:
    left, right = st.columns(2)
    with left:
        category = st.selectbox("Choose a category field", categorical_cols)
        metric = st.selectbox("Choose a numeric metric", numeric_cols)
        grouped = df.groupby(category, dropna=False)[metric].sum().sort_values(ascending=False).head(15)
        st.subheader(f"{metric} by {category}")
        st.bar_chart(grouped)
    with right:
        st.subheader("Data Distribution")
        selected = st.selectbox("Choose a field to analyse", numeric_cols, key="distribution")
        st.line_chart(df[selected].reset_index(drop=True).head(500))

st.header("4. AI Business Insights Assistant")
st.caption("Rule-based demo assistant: generates data-backed summaries from the loaded dataset.")

question = st.text_input("Ask a question", placeholder="Example: Which region performs best?")
if st.button("Generate Insight"):
    q = question.lower()
    if not question.strip():
        st.warning("Enter a question first.")
    elif not numeric_cols:
        st.warning("No numeric columns available for analysis.")
    elif categorical_cols and any(word in q for word in ["region", "category", "product", "best", "highest", "group"]):
        group_col = next((c for c in categorical_cols if c.lower() in q), categorical_cols[0])
        metric_col = sales_col or numeric_cols[0]
        result = df.groupby(group_col)[metric_col].sum().sort_values(ascending=False)
        st.success(f"Highest {metric_col} is from {result.index[0]} with {result.iloc[0]:,.2f} using {group_col}.")
        st.dataframe(result.head(10).rename("Total " + metric_col))
    elif any(word in q for word in ["profit", "sales", "revenue", "total", "average"]):
        col = profit_col if "profit" in q and profit_col else sales_col if sales_col else numeric_cols[0]
        st.success(f"{col}: total = {df[col].sum():,.2f}; average = {df[col].mean():,.2f}; maximum = {df[col].max():,.2f}.")
    else:
        st.info("Dataset summary: " + str(len(df)) + " records, " + str(len(df.columns)) + " columns, and " + str(df.isna().sum().sum()) + " missing values. Try asking about sales, profit, region, or category.")

st.header("5. Data Quality")
quality = pd.DataFrame({
    "Check": ["Missing values", "Duplicate rows", "Rows", "Columns"],
    "Result": [
        int(df.isna().sum().sum()),
        int(df.duplicated().sum()),
        len(df),
        len(df.columns)
    ]
})
st.dataframe(quality, use_container_width=True)

st.download_button(
    "Download Data Quality Report",
    quality.to_csv(index=False).encode("utf-8"),
    file_name="data_quality_report.csv",
    mime="text/csv"
)

st.success("Capstone demo loaded successfully.")
st.caption("Note: The insight assistant uses transparent Pandas-based rules. It does not connect to an external generative AI model.")
