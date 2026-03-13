import pandas as pd
from sklearn.cluster import KMeans

# Load dataset
df = pd.read_csv("data/processed_data.csv")

# Convert Order Date to datetime
df['Order Date'] = pd.to_datetime(df['Order Date'])

# Create snapshot date (latest order date)
snapshot = df['Order Date'].max() + pd.Timedelta(days=1)

# Calculate RFM metrics
rfm = df.groupby('Customer ID').agg({
    'Order Date': lambda x: (snapshot - x.max()).days,
    'Order ID': 'count',
    'Sales': 'sum'
})

# Rename columns
rfm.columns = ['Recency','Frequency','Monetary']

# Apply KMeans clustering
kmeans = KMeans(n_clusters=4, random_state=42)
rfm['Segment'] = kmeans.fit_predict(rfm)

rfm.to_csv("data/customer_segments.csv")
print("Customer segmentation completed")

print(rfm.head())