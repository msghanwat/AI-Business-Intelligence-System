import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("../data/cleaned_superstore.csv")

st.title("AI Driven Business Intelligence Dashboard")

st.header("Executive Summary")

st.metric("Total Revenue", round(df['Sales'].sum(),2))
st.metric("Total Profit", round(df['Profit'].sum(),2))

sales = df.groupby('Order Date')['Sales'].sum()

fig, ax = plt.subplots()

sales.plot(ax=ax)

st.pyplot(fig)

st.header("Top Categories")

cat = df.groupby('Category')['Sales'].sum()

st.bar_chart(cat)

st.header("Top Regions")

region = df.groupby('Region')['Sales'].sum()

st.bar_chart(region)