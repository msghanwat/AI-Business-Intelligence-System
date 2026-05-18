import pandas as pd

# -------------------------------
# Load datasets
# -------------------------------
superstore = pd.read_csv("../data/processed_data.csv")
retail = pd.read_csv("../data/online_retail.csv", encoding='ISO-8859-1')

# -------------------------------
# Clean Superstore
# -------------------------------
superstore['Order Date'] = pd.to_datetime(superstore['Order Date'])

# -------------------------------
# Clean Retail
# -------------------------------
retail = retail[['InvoiceNo','Description','Quantity','Country']]
retail.dropna(inplace=True)
retail = retail[retail['Quantity'] > 0]

# -------------------------------
# Aggregate Retail Data
# -------------------------------
retail_summary = retail.groupby('Description').agg({
    'Quantity':'sum'
}).reset_index()

retail_summary.rename(columns={
    'Description':'Product',
    'Quantity':'Total_Quantity_Sold'
}, inplace=True)

# -------------------------------
# Aggregate Superstore Data
# -------------------------------
sales_summary = superstore.groupby('Category').agg({
    'Sales':'sum',
    'Profit':'sum'
}).reset_index()

# -------------------------------
# Save Data Mart
# -------------------------------
sales_summary.to_csv("../data/sales_summary.csv", index=False)
retail_summary.to_csv("../data/product_summary.csv", index=False)

print("✅ Data Mart Created Successfully")