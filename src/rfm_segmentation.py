"""
Customer segmentation using RFM analysis + K-Means clustering.

RFM = Recency (days since last order), Frequency (number of orders),
Monetary (total spend). Run from the project root:  python src/rfm_segmentation.py
"""

import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

RANDOM_STATE = 42
N_CLUSTERS = 4
SEGMENT_NAMES = ["Champions", "Loyal Customers", "At Risk", "Lost Customers"]

# ---------------------------------------------------------------
# 1. Load data
# ---------------------------------------------------------------
df = pd.read_csv("data/processed_data.csv")
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Snapshot date = one day after the latest order in the data
snapshot = df["Order Date"].max() + pd.Timedelta(days=1)

# ---------------------------------------------------------------
# 2. Calculate RFM metrics per customer
# ---------------------------------------------------------------
rfm = df.groupby("Customer ID").agg(
    Recency=("Order Date", lambda x: (snapshot - x.max()).days),
    Frequency=("Order ID", "nunique"),   # distinct orders, not order lines
    Monetary=("Sales", "sum"),
)

# ---------------------------------------------------------------
# 3. Prepare features for clustering
#    - log1p reduces the skew in Frequency / Monetary (a few big spenders)
#    - StandardScaler puts all three on the same scale, otherwise
#      Monetary (large numbers) would dominate K-Means distances
# ---------------------------------------------------------------
features = np.log1p(rfm[["Recency", "Frequency", "Monetary"]])
X = StandardScaler().fit_transform(features)

# ---------------------------------------------------------------
# 4. Check that 4 clusters is a sensible choice (silhouette score)
# ---------------------------------------------------------------
print("Silhouette score by number of clusters (higher = better separated):")
for k in range(2, 7):
    labels_k = KMeans(n_clusters=k, random_state=RANDOM_STATE, n_init=10).fit_predict(X)
    print(f"  k={k}: {silhouette_score(X, labels_k):.3f}")

# ---------------------------------------------------------------
# 5. Final model
# ---------------------------------------------------------------
kmeans = KMeans(n_clusters=N_CLUSTERS, random_state=RANDOM_STATE, n_init=10)
rfm["Segment_ID"] = kmeans.fit_predict(X)

# ---------------------------------------------------------------
# 6. Name the segments from the data (cluster numbers are arbitrary)
#    value score = high Frequency + high Monetary + LOW Recency
#    Clusters are ranked by that score: best -> "Champions", worst -> "Lost"
# ---------------------------------------------------------------
centers = pd.DataFrame(kmeans.cluster_centers_, columns=["Recency", "Frequency", "Monetary"])
centers["value_score"] = centers["Frequency"] + centers["Monetary"] - centers["Recency"]
ranked_ids = centers.sort_values("value_score", ascending=False).index

id_to_name = {cluster_id: name for cluster_id, name in zip(ranked_ids, SEGMENT_NAMES)}
rfm["Segment"] = rfm["Segment_ID"].map(id_to_name)

# ---------------------------------------------------------------
# 7. Save + show a profile so the segments can be explained
# ---------------------------------------------------------------
rfm = rfm.reset_index()
rfm.to_csv("data/customer_segments.csv", index=False)

profile = (
    rfm.groupby("Segment")
    .agg(
        Customers=("Customer ID", "count"),
        Avg_Recency_Days=("Recency", "mean"),
        Avg_Orders=("Frequency", "mean"),
        Avg_Spend=("Monetary", "mean"),
    )
    .round(1)
    .reindex(SEGMENT_NAMES)
)

print("\nCustomer segmentation completed")
print("\nSegment profile:")
print(profile)
