import pandas as pd
import os

print("Creating Data Mart for Power BI...")

# Load processed dataset
df = pd.read_csv("data/processed_data.csv")

# Convert date column
df['Order Date'] = pd.to_datetime(df['Order Date'])

# Create time columns
df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month

# ----------------------------------
# 1️⃣ Sales Summary Table
# ----------------------------------

sales_summary = df.groupby(['Year', 'Month', 'Category']).agg(
    Total_Sales=('Sales', 'sum'),
    Total_Profit=('Profit', 'sum'),
    Total_Quantity=('Quantity', 'sum')
).reset_index()

# ----------------------------------
# 2️⃣ Region Sales Table
# ----------------------------------

region_sales = df.groupby(['Region']).agg(
    Total_Sales=('Sales', 'sum'),
    Total_Profit=('Profit', 'sum')
).reset_index()

# ----------------------------------
# 3️⃣ Customer Sales Table
# ----------------------------------

customer_sales = df.groupby(['Customer ID']).agg(
    Total_Sales=('Sales', 'sum'),
    Total_Orders=('Order ID', 'nunique')
).reset_index()

# ----------------------------------
# Save tables for Power BI
# ----------------------------------

os.makedirs("data", exist_ok=True)

sales_summary.to_csv("data/powerbi_sales_summary.csv", index=False)
region_sales.to_csv("data/powerbi_region_sales.csv", index=False)
customer_sales.to_csv("data/powerbi_customer_sales.csv", index=False)

print("Data Mart Created Successfully!")
print("Files generated:")
print("- powerbi_sales_summary.csv")
print("- powerbi_region_sales.csv")
print("- powerbi_customer_sales.csv")