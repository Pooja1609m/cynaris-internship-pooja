
import os
import uuid
import json
import io

import pandas as pd
import plotly.express as px
import plotly.utils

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
