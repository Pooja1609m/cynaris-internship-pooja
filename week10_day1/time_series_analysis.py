
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.tsa.arima.model import ARIMA
from pathlib import Path

# Project folders
OUTPUT = Path("week10_day1")
EVIDENCE = OUTPUT / "evidence"
OUTPUT.mkdir(exist_ok=True)
EVIDENCE.mkdir(exist_ok=True)

# 1. Load dataset
DATA_PATH = Path("week2_day4/cleaned_dataset.csv")

df = pd.read_csv(DATA_PATH)
df["sale_date"] = pd.to_datetime(df["sale_date"])

# 2. Aggregate sales monthly
monthly_sales = (
    df.set_index("sale_date")["sales_amount"]
    .resample("MS")
    .sum()
)

monthly_sales = monthly_sales.asfreq("MS", fill_value=0)

print("Monthly Sales Data:")
print(monthly_sales)

# 3. Trend analysis using moving average
trend = monthly_sales.rolling(
    window=3,
    min_periods=1
).mean()

# 4. Seasonal decomposition
# Use period 2 when there are at least 4 observations.
# Otherwise, skip decomposition because there is insufficient data.
if len(monthly_sales) >= 4:
    decomposition = seasonal_decompose(
        monthly_sales,
        model="additive",
        period=2,
        extrapolate_trend="freq"
    )

    decomposition.plot()
    plt.suptitle("Sales Time Series Decomposition", y=1.02)
    plt.tight_layout()
    plt.savefig(EVIDENCE / "02_seasonality_decomposition.png")
    plt.close()

    print("\nSeasonal decomposition completed.")
else:
    print("\nNot enough observations for seasonal decomposition.")

# 5. ARIMA model
model = ARIMA(
    monthly_sales,
    order=(1, 1, 1)
)

fitted_model = model.fit()

# Forecast next 3 months
forecast = fitted_model.forecast(steps=3)

# 6. Save analysis outputs
monthly_sales.to_csv(
    OUTPUT / "monthly_sales.csv",
    header=["sales"]
)

forecast.to_csv(
    OUTPUT / "arima_forecast.csv",
    header=["forecast"]
)

with open(OUTPUT / "arima_model_summary.txt", "w") as file:
    file.write(str(fitted_model.summary()))

# 7. Trend visualization
plt.figure(figsize=(10, 5))
plt.plot(monthly_sales, marker="o", label="Monthly Sales")
plt.plot(trend, label="3-Month Moving Average")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales Amount")
plt.legend()
plt.tight_layout()

plt.savefig(EVIDENCE / "01_sales_trend.png")
plt.close()

# 8. ARIMA forecast visualization
plt.figure(figsize=(10, 5))
plt.plot(monthly_sales, marker="o", label="Historical Sales")
plt.plot(forecast, marker="o", label="ARIMA Forecast")

plt.title("Three-Month Sales Forecast using ARIMA")
plt.xlabel("Month")
plt.ylabel("Sales Amount")
plt.legend()
plt.tight_layout()

plt.savefig(EVIDENCE / "03_arima_forecast.png")
plt.close()

# 9. Final results
print("\nW10D1 TIME SERIES ANALYSIS COMPLETED!")
print("Monthly observations:", len(monthly_sales))
print("ARIMA order: (1, 1, 1)")

print("\nThree-Month ARIMA Forecast:")
print(forecast)

print("\nAll files saved in:", OUTPUT)
