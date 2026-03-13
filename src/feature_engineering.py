import pandas as pd
import os

# Load dataset
df = pd.read_csv("data/cleaned_superstore.csv")

# Convert Order Date (DD-MM-YYYY)
df['Order Date'] = pd.to_datetime(df['Order Date'], format='%d-%m-%Y')

# Sort by date
df = df.sort_values(by='Order Date')

# Extract time features
df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month
df['Day'] = df['Order Date'].dt.day
df['Weekday'] = df['Order Date'].dt.weekday

# Business features
df['Profit_Margin'] = df['Profit'] / df['Sales']
df['Revenue_per_Order'] = df['Sales'] / df['Quantity'].replace(0,1)

# Order value category
df['Order_Value_Category'] = pd.cut(
    df['Sales'],
    bins=[0,100,500,1000,5000],
    labels=['Low','Medium','High','Very High']
)

# Ensure folder exists
os.makedirs("data", exist_ok=True)

# Save processed dataset
df.to_csv("data/processed_data.csv", index=False)

print("Feature Engineering Completed Successfully")
print("Dataset Shape:", df.shape)