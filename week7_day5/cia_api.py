
import os
import uuid
import json
import io

import pandas as pd
import plotly.express as px
import plotly.utils
from fastapi.responses import FileResponse
from groq import Groq
from week8_day1.ppt_export import create_executive_ppt
from week8_day2.business_narrative import generate_business_narrative
from week8_day2.ppt_export import create_business_ppt

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from pandasai import SmartDataframe
from week7_day5.ollama_llm import OllamaLLM


app = FastAPI(title="CIA AI Data Analyst")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

datasets = {}

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_DIR = os.path.join(BASE_DIR, "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)


class QueryRequest(BaseModel):
    dataset_id: str
    question: str


@app.get("/")
def home():
    return {"message": "CIA AI Data Analyst API is running"}


@app.post("/cia/upload")
async def upload_csv(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".csv"):
        raise HTTPException(status_code=400, detail="Please upload a CSV file")

    contents = await file.read()

    if not contents:
        raise HTTPException(status_code=400, detail="The uploaded file is empty")

    if len(contents) > 10 * 1024 * 1024:
        raise HTTPException(status_code=400, detail="File size must be below 10 MB")

    try:
        df = pd.read_csv(io.BytesIO(contents))
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"Invalid CSV: {exc}")

    if df.empty:
        raise HTTPException(status_code=400, detail="CSV contains no data rows")

    dataset_id = str(uuid.uuid4())
    datasets[dataset_id] = df

    return {
        "message": "CSV uploaded successfully",
        "dataset_id": dataset_id,
        "filename": file.filename,
        "rows": len(df),
        "columns": list(df.columns),
        "preview": df.head().fillna("").to_dict(orient="records")
    }


def generate_chart(df, question):
    q = question.lower()

    metric = "sales_amount"

    if "profit" in q:
        metric = "profit"
    elif "quantity" in q or "units sold" in q:
        metric = "quantity"

    chart_df = None
    title = ""
    chart_type = "bar"
    category_column = None

    if "category" in q:
        category_column = "category"
        title = f"{'Profit' if metric == 'profit' else 'Quantity' if metric == 'quantity' else 'Revenue'} by Category"

    elif "region" in q:
        category_column = "region"
        title = f"{'Profit' if metric == 'profit' else 'Quantity' if metric == 'quantity' else 'Revenue'} by Region"

    elif "product" in q:
        category_column = "product"
        title = f"Top Products by {'Profit' if metric == 'profit' else 'Revenue'}"

    elif "month" in q or "monthly" in q or "trend" in q:
        if "sale_date" not in df.columns:
            return None, None

        temp = df.copy()
        temp["sale_date"] = pd.to_datetime(temp["sale_date"], errors="coerce")
        temp = temp.dropna(subset=["sale_date"])
        temp["month"] = temp["sale_date"].dt.to_period("M").astype(str)

        chart_df = (
            temp.groupby("month")[metric]
            .sum()
            .reset_index()
            .sort_values("month")
        )

        category_column = "month"
        title = f"Monthly {'Profit' if metric == 'profit' else 'Revenue'} Trend"
        chart_type = "line"

    if category_column and chart_df is None:
        chart_df = (
            df.groupby(category_column)[metric]
            .sum()
            .reset_index()
            .sort_values(metric, ascending=False)
        )

    if chart_df is None or chart_df.empty:
        return None, None

    if "product" in q:
        chart_df = chart_df.head(10)

    labels = chart_df[category_column].astype(str).tolist()
    values = chart_df[metric].astype(float).tolist()

    chart_data = {
        "type": chart_type,
        "title": title,
        "labels": labels,
        "datasets": [{
            "label": metric.replace("_", " ").title(),
            "data": values
        }]
    }

    if chart_type == "line":
        fig = px.line(chart_df, x=category_column, y=metric, title=title, markers=True)
    else:
        fig = px.bar(chart_df, x=category_column, y=metric, title=title)

    plotly_json = json.loads(
        json.dumps(fig, cls=plotly.utils.PlotlyJSONEncoder)
    )

    return chart_data, plotly_json


def build_pandas_answer(df, question):
    q = question.lower()

    metric = "sales_amount"

    if "profit" in q:
        metric = "profit"
    elif "quantity" in q or "units sold" in q:
        metric = "quantity"

    if "category" in q:
        column = "category"
    elif "region" in q:
        column = "region"
    elif "product" in q:
        column = "product"
    elif "month" in q or "monthly" in q or "trend" in q:
        temp = df.copy()
        temp["sale_date"] = pd.to_datetime(temp["sale_date"], errors="coerce")
        temp = temp.dropna(subset=["sale_date"])
        temp["month"] = temp["sale_date"].dt.to_period("M").astype(str)
        summary = temp.groupby("month")[metric].sum().sort_index()
        return "Monthly totals:\n" + summary.to_string()

    else:
        return None

    summary = df.groupby(column)[metric].sum().sort_values(ascending=False)

    if "product" in q:
        summary = summary.head(10)

    highest_name = summary.index[0]
    highest_value = summary.iloc[0]

    return (
        f"Total {metric.replace('_', ' ')} by {column}:\n"
        f"{summary.to_string()}\n\n"
        f"Highest {column}: {highest_name} "
        f"(₹{highest_value:,.2f})"
    )


@app.post("/cia/analyze")
async def analyze_data(request: QueryRequest):
    dataset_id = request.dataset_id
    question = request.question.strip()

    if dataset_id not in datasets:
        raise HTTPException(status_code=404, detail="Dataset not found. Upload the CSV again.")

    if not question:
        raise HTTPException(status_code=400, detail="Please enter a question")

    df = datasets[dataset_id]

    try:
        # Fast Pandas calculation for supported analytical questions
        answer = build_pandas_answer(df, question)

        # Use PandasAI and Ollama for questions outside supported summaries
        if answer is None:
            llm = OllamaLLM(model="qwen2.5:3b")

            sdf = SmartDataframe(
                df.copy(),
                config={
                    "llm": llm,
                    "enable_cache": False,
                    "save_charts": False
                }
            )

            answer = str(sdf.chat(question))

        chart, plotly_json = generate_chart(df, question)

        return {
            "question": question,
            "answer": str(answer),
            "chart": chart,
            "plotly_json": plotly_json,
            "rows_analyzed": len(df),
            "columns_analyzed": list(df.columns)
        }

    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(exc)}")


@app.get("/cia/dataset/{dataset_id}")
def get_dataset(dataset_id: str):
    if dataset_id not in datasets:
        raise HTTPException(status_code=404, detail="Dataset not found")

    df = datasets[dataset_id]

    return {
        "dataset_id": dataset_id,
        "rows": len(df),
        "columns": list(df.columns),
        "preview": df.head().fillna("").to_dict(orient="records")
    }

# ==========================================
# W8D1 - EXECUTIVE SUMMARY GENERATION
# ==========================================

reports = {}

REPORT_DIR = os.path.join(BASE_DIR, "executive_reports")
os.makedirs(REPORT_DIR, exist_ok=True)


def generate_five_insights(df):
    """Generate five factual insights from the uploaded dataset."""

    insights = []

    # Insight 1: Dataset quality
    insights.append(
        f"The dataset contains {len(df)} rows and "
        f"{len(df.columns)} columns, with "
        f"{df.isna().sum().sum()} missing values and "
        f"{df.duplicated().sum()} duplicate rows."
    )

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    categorical_columns = df.select_dtypes(
        include=["object", "category"]
    ).columns.tolist()

    date_columns = [
        col for col in df.columns
        if "date" in col.lower() or "time" in col.lower()
    ]

    # Insight 2: Numeric performance
    if numeric_columns:
        col = numeric_columns[0]
        insights.append(
            f"The average {col} is {df[col].mean():,.2f}, "
            f"with a total of {df[col].sum():,.2f}."
        )
    else:
        insights.append(
            "The dataset contains no numeric columns for numerical analysis."
        )

    # Insight 3: Category analysis
    if categorical_columns:
        col = categorical_columns[0]
        counts = df[col].dropna().astype(str).value_counts()

        if not counts.empty:
            insights.append(
                f"For {col}, the most frequent value is "
                f"{counts.index[0]}, appearing {counts.iloc[0]} times."
            )
        else:
            insights.append(
                f"The {col} column has no non-empty values."
            )
    else:
        insights.append("No categorical columns were found.")

    # Insight 4: Date range
    date_found = False

    for col in date_columns:
        dates = pd.to_datetime(
            df[col], errors="coerce"
        ).dropna()

        if not dates.empty:
            insights.append(
                f"The {col} column covers the period from "
                f"{dates.min().date()} to {dates.max().date()}."
            )
            date_found = True
            break

    if not date_found:
        insights.append(
            "No usable date column was found for time-based trend analysis."
        )

    # Insight 5: Numeric range
    if numeric_columns:
        col = numeric_columns[0]
        insights.append(
            f"The minimum {col} is {df[col].min():,.2f} "
            f"and the maximum is {df[col].max():,.2f}."
        )
    else:
        insights.append(
            "Further numerical analysis requires numeric data columns."
        )

    return insights


@app.post("/cia/executive-summary")
async def create_executive_summary(request: QueryRequest):

    dataset_id = request.dataset_id

    if dataset_id not in datasets:
        raise HTTPException(
            status_code=404,
            detail="Dataset not found. Upload the CSV again."
        )

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise HTTPException(
            status_code=500,
            detail="GROQ_API_KEY is not configured."
        )

    try:
        df = datasets[dataset_id]

        # Generate five factual insights
        insights = generate_five_insights(df)

        # Connect to Groq
        client = Groq(api_key=api_key)

        prompt = (
            "You are a professional business data analyst. "
            "Create an executive summary of approximately 200 words "
            "using these five factual data insights:\n\n"
            + "\n".join(
                f"{i + 1}. {insight}"
                for i, insight in enumerate(insights)
            )
            + "\n\nInclude overall performance, key findings, "
            "opportunities, risks and actionable recommendations. "
            "Do not invent facts or numbers."
        )

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are an expert business intelligence analyst."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.3,
            max_tokens=600
        )

        summary = response.choices[0].message.content.strip()

        # General recommendations based on the analysis workflow
        recommendations = [
            "Investigate missing values and duplicate records before reporting.",
            "Review numerical metrics to identify performance opportunities.",
            "Monitor the most frequent category and evaluate its significance.",
            "Use available date information to track performance over time.",
            "Review minimum, maximum and average values for unusual patterns."
        ]

        # Generate PowerPoint
        report_id = str(uuid.uuid4())

        ppt_path = os.path.join(
            REPORT_DIR,
            f"executive_report_{report_id}.pptx"
        )

        create_executive_ppt(
            insights=insights,
            recommendations=recommendations,
            summary=summary,
            output_path=ppt_path
        )

        reports[report_id] = ppt_path

        return {
            "message": "Executive report generated successfully",
            "report_id": report_id,
            "insights": insights,
            "summary": summary,
            "recommendations": recommendations,
            "rows_analyzed": len(df),
            "columns_analyzed": len(df.columns),
            "ppt_download_url": (
                f"/cia/executive-summary/{report_id}/ppt"
            )
        }

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Executive report generation failed: {str(exc)}"
        )


@app.get("/cia/executive-summary/{report_id}/ppt")
def download_executive_ppt(report_id: str):

    if report_id not in reports:
        raise HTTPException(
            status_code=404,
            detail="Executive report not found."
        )

    ppt_path = reports[report_id]

    if not os.path.exists(ppt_path):
        raise HTTPException(
            status_code=404,
            detail="PowerPoint file not found."
        )

    return FileResponse(
        path=ppt_path,
        filename="CIA_Executive_Report.pptx",
        media_type=(
            "application/vnd.openxmlformats-officedocument."
            "presentationml.presentation"
        )
    )

# ==========================================
# W8D2 - AI BUSINESS RECOMMENDATIONS
# ==========================================

BUSINESS_REPORT_DIR = os.path.join(
    BASE_DIR,
    "business_reports"
)

os.makedirs(BUSINESS_REPORT_DIR, exist_ok=True)

business_reports = {}


def generate_business_insights(df):
    """Generate exactly five factual business insights."""

    insights = []

    # Insight 1: Dataset quality
    insights.append(
        f"The dataset contains {len(df)} records and "
        f"{len(df.columns)} columns, with "
        f"{df.isna().sum().sum()} missing values and "
        f"{df.duplicated().sum()} duplicate records."
    )

    # Prepare numeric sales and profit columns
    sales_col = "sales_amount" if "sales_amount" in df.columns else None
    profit_col = "profit" if "profit" in df.columns else None

    numeric_cols = df.select_dtypes(include="number").columns.tolist()

    if sales_col:
        sales = pd.to_numeric(df[sales_col], errors="coerce")
        insights.append(
            f"Total sales are {sales.sum():,.2f}, "
            f"with average sales of {sales.mean():,.2f}."
        )
    elif numeric_cols:
        col = numeric_cols[0]
        values = pd.to_numeric(df[col], errors="coerce")
        insights.append(
            f"The average {col} is {values.mean():,.2f}, "
            f"with a total of {values.sum():,.2f}."
        )
    else:
        insights.append("No numeric sales data was available for analysis.")

    if profit_col:
        profit = pd.to_numeric(df[profit_col], errors="coerce")
        insights.append(
            f"Total profit is {profit.sum():,.2f}, "
            f"with average profit of {profit.mean():,.2f}."
        )
    else:
        insights.append("A dedicated profit column was not available.")

    # Insight 4: Top-performing region
    if sales_col and "region" in df.columns:
        temp = pd.DataFrame({
            "region": df["region"],
            "sales": sales
        }).dropna()

        region_sales = temp.groupby("region")["sales"].sum()

        if not region_sales.empty:
            top_region = region_sales.idxmax()
            insights.append(
                f"The highest-sales region is {top_region}, "
                f"with sales of {region_sales.max():,.2f}."
            )
        else:
            insights.append("Region-wise sales could not be calculated.")
    else:
        insights.append("Region-wise sales analysis was not available.")

    # Insight 5: Top-performing category
    if sales_col and "category" in df.columns:
        temp = pd.DataFrame({
            "category": df["category"],
            "sales": sales
        }).dropna()

        category_sales = temp.groupby("category")["sales"].sum()

        if not category_sales.empty:
            top_category = category_sales.idxmax()
            insights.append(
                f"The highest-sales category is {top_category}, "
                f"with sales of {category_sales.max():,.2f}."
            )
        else:
            insights.append("Category-wise sales could not be calculated.")
    else:
        insights.append("Category-wise sales analysis was not available.")

    return insights


def generate_business_recommendations(insights):
    """Generate five actionable recommendations using Groq."""

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY environment variable is missing.")

    client = Groq(api_key=api_key)

    prompt = (
        "You are a senior business consultant. "
        "Based only on the five verified insights below, "
        "write exactly five practical, actionable business recommendations. "
        "Do not invent data, numbers, or findings. "
        "Return only a numbered list.\n\n"
        + "\n".join(
            f"{i + 1}. {insight}"
            for i, insight in enumerate(insights)
        )
    )

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "You provide practical, evidence-based business recommendations."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3,
        max_tokens=500
    )

    result = response.choices[0].message.content.strip()

    recommendations = []

    for line in result.splitlines():
        cleaned = line.strip()

        if cleaned:
            cleaned = cleaned.lstrip("0123456789.):- ").strip()

            if cleaned:
                recommendations.append(cleaned)

    if len(recommendations) < 5:
        raise ValueError(
            "AI did not generate five recommendations. Please try again."
        )

    return recommendations[:5]


@app.post("/cia/business-recommendations")
async def create_business_recommendations(request: QueryRequest):

    dataset_id = request.dataset_id

    if dataset_id not in datasets:
        raise HTTPException(
            status_code=404,
            detail="Dataset not found. Upload the CSV again."
        )

    try:
        df = datasets[dataset_id]

        # Generate five factual business insights
        insights = generate_business_insights(df)

        # Generate approximately 200-word AI narrative
        summary = generate_business_narrative(insights)

        # Generate five actionable recommendations
        recommendations = generate_business_recommendations(insights)

        # Create PowerPoint report
        report_id = str(uuid.uuid4())

        ppt_path = os.path.join(
            BUSINESS_REPORT_DIR,
            f"business_report_{report_id}.pptx"
        )

        create_business_ppt(
            insights=insights,
            recommendations=recommendations,
            summary=summary,
            output_path=ppt_path
        )

        business_reports[report_id] = ppt_path

        return {
            "message": "Business recommendations report generated successfully",
            "report_id": report_id,
            "insights": insights,
            "summary": summary,
            "recommendations": recommendations,
            "rows_analyzed": len(df),
            "columns_analyzed": len(df.columns),
            "ppt_download_url": (
                f"/cia/business-recommendations/{report_id}/ppt"
            )
        }

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Business recommendations generation failed: {str(exc)}"
        )


@app.get("/cia/business-recommendations/{report_id}/ppt")
def download_business_ppt(report_id: str):

    if report_id not in business_reports:
        raise HTTPException(
            status_code=404,
            detail="Business report not found."
        )

    ppt_path = business_reports[report_id]

    if not os.path.exists(ppt_path):
        raise HTTPException(
            status_code=404,
            detail="PowerPoint file not found."
        )

    return FileResponse(
        path=ppt_path,
        filename="CIA_Business_Recommendations_Report.pptx",
        media_type=(
            "application/vnd.openxmlformats-officedocument."
            "presentationml.presentation"
        )
    )

