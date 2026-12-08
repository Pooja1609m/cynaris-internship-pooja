
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from prophet import Prophet
from pathlib import Path

# Create output directory
OUTPUT_DIR = Path("week10_day2/outputs")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Generate simulated Indian market monthly sales data
np.random.seed(42)

dates = pd.date_range(start="2022-01-01", periods=48, freq="MS")
trend = np.linspace(100000, 180000, 48)
seasonality = 15000 * np.sin(2 * np.pi * np.arange(48) / 12)
noise = np.random.normal(0, 5000, 48)

df = pd.DataFrame({
    "ds": dates,
    "y": trend + seasonality + noise
})

# Save historical data
df.to_csv("week10_day2/data/indian_market_sales.csv", index=False)

# Train Prophet model
model = Prophet(
    yearly_seasonality=True,
    weekly_seasonality=False,
    daily_seasonality=False
)

model.fit(df)

# Forecast next 12 months
future = model.make_future_dataframe(periods=12, freq="MS")
forecast = model.predict(future)

# Save forecast results
forecast[["ds", "yhat", "yhat_lower", "yhat_upper"]].to_csv(
    OUTPUT_DIR / "market_forecast.csv", index=False
)

# Plot forecast
fig = model.plot(forecast)
plt.title("Indian Market Sales Forecast - Prophet")
plt.xlabel("Month")
plt.ylabel("Sales (INR)")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "prophet_forecast.png")
plt.close()

print("W10D2 PROPHET FORECASTING COMPLETED!")
print("Historical records:", len(df))
print("Forecast months:", 12)
print("Average forecast sales:", round(forecast.tail(12)["yhat"].mean(), 2))
print("Forecast CSV and chart saved successfully.")
