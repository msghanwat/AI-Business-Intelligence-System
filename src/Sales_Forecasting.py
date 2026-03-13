import pandas as pd
from prophet import Prophet
import matplotlib.pyplot as plt
import os
import joblib

# Load dataset 
df = pd.read_csv("data/cleaned_superstore.csv")

# Convert date format
df['Order Date'] = pd.to_datetime(df['Order Date'], format="%d-%m-%Y")

# Aggregate daily sales
sales = df.groupby('Order Date')['Sales'].sum().reset_index()

# Rename columns for Prophet
sales.columns = ['ds', 'y']

sales = sales.sort_values('ds')

# Create Prophet model
model = Prophet()

# Train model
model.fit(sales)

# Forecast next 180 days
future = model.make_future_dataframe(periods=180)

forecast = model.predict(future)

# Plot forecast
fig = model.plot(forecast)
plt.title("Sales Forecast (Next 6 Months)")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.show()

# Create folders if not exist
#os.makedirs("../models", exist_ok=True)
#os.makedirs("../data", exist_ok=True)

# Save trained model
joblib.dump(model, "models/sales_forecast_model.pkl")

# ⭐ Save forecast results for Power BI
forecast_output = forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']]

forecast_output.to_csv("data/sales_forecast.csv", index=False)

print("Sales forecasting model saved successfully!")
print("Forecast file saved as sales_forecast.csv")