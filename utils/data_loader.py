import pandas as pd
import joblib
import streamlit as st

@st.cache_data
def load_data():
    df = pd.read_csv("data/processed_data.csv")
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    return df

@st.cache_data
def load_segments():
    return pd.read_csv("data/customer_segments.csv")

@st.cache_data
def load_forecast():
    return pd.read_csv("data/sales_forecast.csv")

@st.cache_data
def load_recommendations():
    return pd.read_csv("data/product_recommendations.csv")

@st.cache_resource
def load_model():
    return joblib.load("models/churn_xgb.pkl")

def generate_insights(df):
    insights = []

    if df['Sales'].sum() > 100000:
        insights.append("High revenue generated.")

    top_category = df.groupby('Category')['Sales'].sum().idxmax()
    insights.append(f"Top performing category is {top_category}")

    top_region = df.groupby('Region')['Sales'].sum().idxmax()
    insights.append(f"Highest sales from {top_region}")

    return insights