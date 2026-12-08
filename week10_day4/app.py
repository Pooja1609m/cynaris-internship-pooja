
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from pathlib import Path

st.set_page_config(
    page_title="Indian Market Forecast Dashboard",
    page_icon="📈",
    layout="wide"
)

st.title("Indian Market Sales Forecast Dashboard")
st.caption("W10D4 | Prophet + Plotly + Streamlit")

# Load W10D2 forecast output
DATA_FILE = Path("week10_day2/outputs/market_forecast.csv")

if not DATA_FILE.exists():
    st.error("Forecast CSV not found. Complete W10D2 first.")
    st.stop()

df = pd.read_csv(DATA_FILE)
df["ds"] = pd.to_datetime(df["ds"])

# Separate historical and future data
historical = df.dropna(subset=["yhat"]).copy()

# W10D2 forecast file contains the full predicted timeline.
# Identify future dates using the final 12 months.
forecast = historical.tail(12)

# KPI metrics
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Forecast Months",
        len(forecast)
    )

with col2:
    st.metric(
        "Average Forecast Sales",
        f"₹{forecast['yhat'].mean():,.2f}"
    )

with col3:
    st.metric(
        "Maximum Forecast Sales",
        f"₹{forecast['yhat'].max():,.2f}"
    )

st.divider()

# Interactive Plotly forecast chart
st.subheader("Sales Forecast Trend")

fig = go.Figure()

fig.add_trace(go.Scatter(
    x=historical["ds"],
    y=historical["yhat"],
    mode="lines",
    name="Predicted Sales",
    line=dict(width=3)
))

fig.add_trace(go.Scatter(
    x=forecast["ds"],
    y=forecast["yhat"],
    mode="lines+markers",
    name="Next 12 Months",
    line=dict(dash="dash", width=3)
))

fig.add_trace(go.Scatter(
    x=forecast["ds"],
    y=forecast["yhat_upper"],
    mode="lines",
    line=dict(width=0),
    showlegend=False
))

fig.add_trace(go.Scatter(
    x=forecast["ds"],
    y=forecast["yhat_lower"],
    mode="lines",
    fill="tonexty",
    name="Forecast Confidence Range",
    line=dict(width=0)
))

fig.update_layout(
    xaxis_title="Month",
    yaxis_title="Sales (INR)",
    hovermode="x unified",
    template="plotly_white"
)

st.plotly_chart(fig, use_container_width=True)

# Forecast data table
st.subheader("Next 12 Months Forecast")

display_df = forecast[
    ["ds", "yhat", "yhat_lower", "yhat_upper"]
].copy()

display_df.columns = [
    "Date",
    "Predicted Sales",
    "Lower Estimate",
    "Upper Estimate"
]

st.dataframe(display_df, use_container_width=True)

# Download forecast
csv = forecast.to_csv(index=False).encode("utf-8")

st.download_button(
    "Download Forecast CSV",
    data=csv,
    file_name="indian_market_forecast.csv",
    mime="text/csv"
)

st.success("Forecast dashboard loaded successfully!")
