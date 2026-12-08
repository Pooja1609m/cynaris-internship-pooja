
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent.parent

FORECAST_FILE = BASE_DIR / "week10_day2" / "outputs" / "market_forecast.csv"
ANOMALY_FILE = BASE_DIR / "week10_day3" / "outputs" / "anomaly_detection_results.csv"

st.title("📊 Sales Forecasting & Anomaly Detection")
st.caption("Week 10 Integrated Sales Analytics Project")

if not FORECAST_FILE.exists():
    st.error(f"Forecast file not found: {FORECAST_FILE}")
    st.stop()

if not ANOMALY_FILE.exists():
    st.error(f"Anomaly file not found: {ANOMALY_FILE}")
    st.stop()

forecast_df = pd.read_csv(FORECAST_FILE)
anomaly_df = pd.read_csv(ANOMALY_FILE)

forecast_df["ds"] = pd.to_datetime(forecast_df["ds"])
anomaly_df["anomaly_detected"] = (
    anomaly_df["anomaly_detected"].astype(str).str.lower() == "true"
)

st.subheader("Sales Forecast Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Forecast Period", f"{len(forecast_df)} records")
col2.metric("Average Predicted Sales", f"{forecast_df['yhat'].mean():,.2f}")
col3.metric("Maximum Predicted Sales", f"{forecast_df['yhat'].max():,.2f}")

st.subheader("12-Month Sales Forecast")

fig = go.Figure()

fig.add_trace(go.Scatter(
    x=forecast_df["ds"],
    y=forecast_df["yhat_upper"],
    mode="lines",
    line=dict(width=0),
    showlegend=False,
    name="Upper Limit"
))

fig.add_trace(go.Scatter(
    x=forecast_df["ds"],
    y=forecast_df["yhat_lower"],
    mode="lines",
    fill="tonexty",
    fillcolor="rgba(0, 100, 200, 0.15)",
    line=dict(width=0),
    name="Forecast Range"
))

fig.add_trace(go.Scatter(
    x=forecast_df["ds"],
    y=forecast_df["yhat"],
    mode="lines+markers",
    name="Predicted Sales"
))

fig.update_layout(
    xaxis_title="Date",
    yaxis_title="Predicted Sales",
    hovermode="x unified"
)

st.plotly_chart(fig, use_container_width=True)

st.download_button(
    "Download Forecast CSV",
    forecast_df.to_csv(index=False),
    file_name="sales_forecast.csv",
    mime="text/csv"
)

st.divider()

st.subheader("Anomaly Detection Overview")

total_transactions = len(anomaly_df)
anomaly_count = int(anomaly_df["anomaly_detected"].sum())
normal_count = total_transactions - anomaly_count
anomaly_rate = (
    anomaly_count / total_transactions * 100
    if total_transactions else 0
)

col1, col2, col3 = st.columns(3)

col1.metric("Total Transactions", total_transactions)
col2.metric("Detected Anomalies", anomaly_count)
col3.metric("Anomaly Rate", f"{anomaly_rate:.2f}%")

st.subheader("Transaction Anomaly Analysis")

fig2 = px.scatter(
    anomaly_df,
    x="transaction_id",
    y="sales_amount",
    color="anomaly_detected",
    color_discrete_map={
        True: "red",
        False: "blue"
    },
    labels={
        "transaction_id": "Transaction ID",
        "sales_amount": "Sales Amount",
        "anomaly_detected": "Anomaly Detected"
    },
    title="Normal Transactions vs Detected Anomalies"
)

st.plotly_chart(fig2, use_container_width=True)

st.subheader("Anomaly Detection Results")

st.dataframe(anomaly_df, use_container_width=True)

st.download_button(
    "Download Anomaly Report",
    anomaly_df.to_csv(index=False),
    file_name="anomaly_detection_report.csv",
    mime="text/csv"
)

st.success("Sales forecasting and anomaly analysis completed!")
