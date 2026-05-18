import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules
from mlxtend.frequent_patterns import fpgrowth

# Load new dataset
df = pd.read_csv("../data/online_retail.csv", encoding='ISO-8859-1')

# Keep required columns
df = df[['InvoiceNo','Description','Quantity']]

# Clean data
df.dropna(inplace=True)
df = df[df['Quantity'] > 0]

# Create basket
basket = df.groupby(['InvoiceNo','Description'])['Quantity']\
.sum().unstack().fillna(0)



# Convert to boolean (memory efficient)
basket = basket > 0

# Reduce number of products (VERY IMPORTANT)
top_products = basket.sum().sort_values(ascending=False).head(1000).index
basket = basket[top_products]

# Apply FP-Growth (instead of Apriori)
freq = fpgrowth(basket, min_support=0.01, use_colnames=True)
print("Frequent Itemsets:", len(freq))

rules = association_rules(freq, metric='confidence', min_threshold=0.2)

# Save output
rules.to_csv("../data/product_recommendations.csv", index=False)

print("✅ Recommendation data created successfully!")
print("Total Rules:", len(rules))