import pandas as pd
import xgboost as xgb
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

df = pd.read_csv("data/customer_segments.csv")

df['Churn'] = (df['Recency'] > 90).astype(int)

X = df[['Recency','Frequency','Monetary']]
y = df['Churn']

X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2)

model = xgb.XGBClassifier()

model.fit(X_train,y_train)

pred = model.predict(X_test)

print("Accuracy:",accuracy_score(y_test,pred))

joblib.dump(model,"models/churn_xgb.pkl")