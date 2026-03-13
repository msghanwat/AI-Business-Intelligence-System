import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules

df = pd.read_csv("data/processed_data.csv")

basket = df.groupby(['Order ID','Sub-Category'])['Quantity']\
.sum().unstack().fillna(0)

basket = basket.applymap(lambda x:1 if x>0 else 0)

freq = apriori(basket,min_support=0.02,use_colnames=True)

rules = association_rules(freq,metric='lift',min_threshold=1)

rules.to_csv("data/product_recommendations.csv")

print(rules.head())