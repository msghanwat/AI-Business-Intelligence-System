import os
import streamlit as st
import plotly.express as px
import pandas as pd
from google import genai

from utils.data_loader import (
    load_data, load_segments, load_forecast, 
    load_recommendations, load_model
)


# -------------------------------
# 🧠 CHART SELECTION FUNCTION
# -------------------------------
def choose_chart(query):
    q = query.lower()

    if "trend" in q or "time" in q or "monthly" in q:
        return "line"

    elif "compare" in q or "category" in q or "product" in q:
        return "bar"

    elif "distribution" in q or "segment" in q:
        return "pie"

    else:
        return "bar"

# -------------------------------
# Config
# -------------------------------
st.set_page_config(
    page_title="AI Business Intelligence System",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)
# -------------------------------
# Gemini API Setup
# -------------------------------
client = genai.Client(api_key="AIzaSyDPqhIlChVCpw1yh4BsymbLVx9XuR1qA94")
st.markdown("""
<style>

/* Main Background */
.stApp {
    background-color: #0E1117;
    color: white;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #161B22;
    border-right: 1px solid #30363D;
}

/* KPI Cards */
[data-testid="metric-container"] {
    background: linear-gradient(145deg, #161B22, #1F2937);
    border: 1px solid #30363D;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.4);
}

/* Metric Labels */
[data-testid="metric-container"] label {
    color: #9CA3AF !important;
    font-size: 15px !important;
}

/* Metric Values */
[data-testid="metric-container"] div {
    color: white !important;
}

/* Titles */
h1, h2, h3 {
    color: white !important;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 20px;
}

.stTabs [data-baseweb="tab"] {
    background-color: #161B22;
    color: white;
    border-radius: 10px;
    padding: 10px 20px;
}

.stTabs [aria-selected="true"] {
    background-color: #2563EB !important;
}

/* Buttons */
.stButton>button {
    background-color: #2563EB;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 20px;
    font-weight: bold;
}

.stButton>button:hover {
    background-color: #1D4ED8;
    color: white;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    border-radius: 10px;
    overflow: hidden;
}

/* Alerts */
.stAlert {
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)
st.markdown("""
# 📊 AI-Powered Business Intelligence Platform

### Real-Time Analytics • Predictive Intelligence • AI Decision Support
""")

# -------------------------------
# Load Data
# -------------------------------
df = load_data()
segments = load_segments()
forecast = load_forecast()
recommendations = load_recommendations()
model = load_model()

# -------------------------------
# Load Data Mart (NEW)
# -------------------------------
sales_summary = pd.read_csv("data/sales_summary.csv")
product_summary = pd.read_csv("data/product_summary.csv")

# -------------------------------
# Sidebar Filters
# -------------------------------
st.sidebar.markdown("## ⚙️ Dashboard Controls")
st.sidebar.info("""
📌 Use filters to analyze:
- Sales performance
- Customer trends
- Regional profitability
- Forecast insights
""")

category = st.sidebar.multiselect(
    "Category", df['Category'].unique(), default=df['Category'].unique()
)
region = st.sidebar.multiselect(
    "Region", df['Region'].unique(), default=df['Region'].unique()
)

filtered_df = df[
    (df['Category'].isin(category)) & (df['Region'].isin(region))
]

# -------------------------------
# 📌 Advanced KPI Section
# -------------------------------
st.subheader("📌 Key Metrics")

# Current values
revenue = filtered_df['Sales'].sum()
profit = filtered_df['Profit'].sum()
orders = filtered_df['Order ID'].nunique()
customers = filtered_df['Customer ID'].nunique()

# Previous period (for comparison)
prev_df = filtered_df.copy()
prev_df = prev_df[prev_df['Order Date'] < filtered_df['Order Date'].max()]

prev_revenue = prev_df['Sales'].sum()
prev_profit = prev_df['Profit'].sum()

# Calculate change
rev_change = revenue - prev_revenue
profit_change = profit - prev_profit

# Layout
col1, col2, col3, col4 = st.columns(4)

# Revenue KPI
col1.metric("💰 Revenue", f"{filtered_df['Sales'].sum():,.0f}")

col2.metric("📈 Profit", f"{filtered_df['Profit'].sum():,.0f}")

col3.metric("🛒 Orders", filtered_df['Order ID'].nunique())

col4.metric("👥 Customers", filtered_df['Customer ID'].nunique())
# -------------------------------
# 🧠 AI Executive Summary
# -------------------------------
st.subheader("🧠 AI Executive Summary")

# Calculate insights
total_sales = filtered_df['Sales'].sum()
total_profit = filtered_df['Profit'].sum()

top_category = (
    filtered_df.groupby('Category')['Sales']
    .sum()
    .sort_values(ascending=False)
    .idxmax()
)

top_region = (
    filtered_df.groupby('Region')['Profit']
    .sum()
    .sort_values(ascending=False)
    .idxmax()
)

avg_profit_margin = (
    filtered_df['Profit'].sum() / filtered_df['Sales'].sum()
) * 100

# Create AI-style insights
insights = []

# Revenue insight
if total_sales > 500000:
    insights.append("📈 Revenue performance is strong with high sales growth.")
else:
    insights.append("⚠️ Revenue is below target. Business expansion strategies recommended.")

# Profit insight
if avg_profit_margin > 15:
    insights.append("💰 Profit margins are healthy and business operations are efficient.")
else:
    insights.append("⚠️ Profit margins are declining. Cost optimization is recommended.")

# Category insight
insights.append(f"🔥 '{top_category}' category is driving maximum sales performance.")

# Region insight
insights.append(f"🌍 '{top_region}' region contributes highest profitability.")

# Churn insight
high_risk_customers = len(segments[segments['Recency'] > 90])

if high_risk_customers > 50:
    insights.append("🤖 High churn-risk customers detected. Retention campaigns suggested.")
else:
    insights.append("✅ Customer retention levels are stable.")

# Forecast insight
future_sales = forecast['yhat'].tail(30).mean()

if future_sales > total_sales / 30:
    insights.append("📦 Sales demand is expected to increase next month.")
else:
    insights.append("📉 Forecast indicates slower future sales growth.")

# Display insights
for insight in insights:
    st.info(insight)

# -------------------------------
# 🚨 Smart Alerts System
# -------------------------------
st.subheader("🚨 Smart Alerts")

# Profit alert
if avg_profit_margin < 10:
    st.error("🚨 Critical Alert: Profit margin is below 10%.")

# High sales opportunity
if total_sales > 1000000:
    st.success("🔥 Opportunity: Sales performance is exceptionally strong.")

# Churn alert
if high_risk_customers > 100:
    st.warning("⚠️ Alert: Large number of customers are at churn risk.")

# Forecast alert
future_growth = forecast['yhat'].tail(30).mean()

if future_growth < total_sales / 30:
    st.warning("📉 Forecast Alert: Sales growth may slow next month.")
else:
    st.success("📈 Forecast indicates positive sales momentum.")

# Region-based alert
worst_region = (
    filtered_df.groupby('Region')['Profit']
    .sum()
    .sort_values()
    .idxmin()
)

st.error(f"🌍 Region Alert: '{worst_region}' region has the lowest profitability.")
# -------------------------------
# Tabs
# -------------------------------
tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8 = st.tabs([
    "📈 Sales Analysis",
    "🔮 Forecasting",
    "👥 Customer Analytics",
    "🤖 Churn Prediction",
    "🛒 Recommendations",
    "📊 Combined Insights",
    "🧠 What-If Analysis",
    "🤖 AI Chatbot"
])

# -------------------------------
# 📈 Sales Analysis
# -------------------------------
with tab1:

    st.title("📈 Executive Sales Analytics")

    # -------------------------------
    # Monthly Sales Trend
    # -------------------------------
    st.subheader("📅 Monthly Revenue Trend")

    monthly_sales = (
        filtered_df.groupby(filtered_df['Order Date'].dt.to_period('M'))['Sales']
        .sum()
        .reset_index()
    )

    monthly_sales['Order Date'] = monthly_sales['Order Date'].astype(str)

    fig1 = px.line(
        monthly_sales,
        x='Order Date',
        y='Sales',
        markers=True,
        title="Monthly Sales Performance",
        template="plotly_dark"
    )
    
    fig1.update_layout(
        paper_bgcolor='#0E1117',
        plot_bgcolor='#0E1117',
        font=dict(color='white'),
        title_font=dict(size=20),
    )

    st.plotly_chart(
        fig1,
        use_container_width=True,
        key="monthly_sales_chart"
    )

    # -------------------------------
    # Category Performance
    # -------------------------------
    st.subheader("🏆 Category Performance")

    category_sales = (
        filtered_df.groupby('Category')[['Sales','Profit']]
        .sum()
        .reset_index()
    )

    fig2 = px.bar(
        category_sales,
        x='Category',
        y='Sales',
        color='Profit',
        title="Sales & Profit by Category",
        barmode='group',
        template="plotly_dark"
    )
  
    fig2.update_layout(
        paper_bgcolor='#0E1117',
        plot_bgcolor='#0E1117',
        font=dict(color='white'),
        title_font=dict(size=20),
    )

    st.plotly_chart(
        fig2,
        use_container_width=True,
        key="category_sales_chart"
    )

    # -------------------------------
    # Regional Analysis
    # -------------------------------
    st.subheader("🌍 Regional Profitability")

    region_profit = (
        filtered_df.groupby('Region')['Profit']
        .sum()
        .reset_index()
    )

    fig3 = px.pie(
        region_profit,
        names='Region',
        values='Profit',
        hole=0.5,
        title="Regional Profit Contribution",
        template="plotly_dark"
    )

    fig3.update_layout(
        paper_bgcolor='#0E1117',
        plot_bgcolor='#0E1117',
        font=dict(color='white'),
        title_font=dict(size=20),
    )
    st.plotly_chart(
        fig3,
        use_container_width=True,
        key="region_profit_chart"
    )

    # -------------------------------
    # AI Insight
    # -------------------------------
    st.subheader("🧠 AI Sales Insights")

    best_category = category_sales.sort_values(
        by='Sales',
        ascending=False
    ).iloc[0]['Category']

    best_region = region_profit.sort_values(
        by='Profit',
        ascending=False
    ).iloc[0]['Region']

    st.success(
        f"🔥 '{best_category}' category is generating maximum revenue."
    )

    st.info(
        f"🌍 '{best_region}' region contributes highest profitability."
    )
# -------------------------------
# 🔮 Forecasting
# -------------------------------
with tab2:

    st.title("🔮 AI Sales Forecasting")

    st.subheader("📈 Future Revenue Prediction")

    fig4 = px.line(
        forecast,
        x='ds',
        y='yhat',
        title="Predicted Sales Trend",
        template="plotly_dark"
    )
    fig4.update_layout(
        paper_bgcolor='#0E1117',
        plot_bgcolor='#0E1117',
        font=dict(color='white'),
        title_font=dict(size=20),
    )

    # Confidence interval
    fig4.add_scatter(
        x=forecast['ds'],
        y=forecast['yhat_upper'],
        mode='lines',
        name='Upper Forecast'
    )

    fig4.add_scatter(
        x=forecast['ds'],
        y=forecast['yhat_lower'],
        mode='lines',
        name='Lower Forecast'
    )

    st.plotly_chart(fig4, use_container_width=True)

    # -------------------------------
    # Forecast Insights
    # -------------------------------
    st.subheader("🧠 Forecast Insights")

    future_avg = forecast['yhat'].tail(30).mean()
    current_avg = filtered_df['Sales'].mean()

    growth = ((future_avg - current_avg) / current_avg) * 100

    st.metric(
        "Expected Growth %",
        f"{growth:.2f}%"
    )

    if growth > 0:
        st.success(
            "📈 Forecast predicts positive sales momentum next month."
        )
    else:
        st.warning(
            "📉 Forecast predicts slower sales growth."
        )
# -------------------------------
# 👥 Customer Analytics
# -------------------------------
with tab3:

    st.markdown("## 👥 Customer Intelligence Dashboard")
    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "👥 Total Customers",
        filtered_df['Customer ID'].nunique()
    )

    col2.metric(
        "🔥 High Value Customers",
        len(segments[segments['Segment'] == 'High Value'])
    )

    col3.metric(
        "⚠️ Churn Risk Customers",
        len(segments[segments['Recency'] > 90])
    )

    st.markdown("---")

    # -------------------------------
    # Segment Distribution
    # -------------------------------
    st.subheader("📊 Customer Segmentation")

    seg_count = (
        segments['Segment']
        .value_counts()
        .reset_index()
    )

    seg_count.columns = ['Segment','Count']

    fig5 = px.pie(
    seg_count,
    names='Segment',
    values='Count',
    hole=0.5,
    title="Customer Segment Distribution",
    color='Segment',
    color_discrete_sequence=px.colors.qualitative.Set2,
    template="plotly_dark"
    )

    fig5.update_layout(
        paper_bgcolor='#0E1117',
        plot_bgcolor='#0E1117',
        font=dict(color='white')
    )

    # Improve labels
    fig5.update_traces(
        textposition='inside',
        textinfo='percent+label'
    )

    # Improve layout
    fig5.update_layout(
        legend_title="Customer Segments",
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=-0.2,
            xanchor="center",
            x=0.5
        )
    )

    st.plotly_chart(
        fig5,
        use_container_width=True,
        key="customer_segment_chart"
    )

    # -------------------------------
    # Top Customers
    # -------------------------------
    st.subheader("🏆 Top Customers")

    top_customers = (
        filtered_df.groupby('Customer ID')['Sales']
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig6 = px.bar(
        top_customers,
        x='Customer ID',
        y='Sales',
        title="Top Revenue Generating Customers",
        template="plotly_dark"
    )
    fig6.update_layout(
        paper_bgcolor='#0E1117',
        plot_bgcolor='#0E1117',
        font=dict(color='white')
    ) 

    st.plotly_chart(fig6, use_container_width=True)

    # -------------------------------
    # Churn Risk
    # -------------------------------
    st.subheader("⚠️ Customer Risk Analysis")

    high_risk = segments[segments['Recency'] > 90]

    st.metric(
        "High Risk Customers",
        len(high_risk)
    )

    if len(high_risk) > 50:
        st.error(
            "🚨 Large number of customers are at churn risk."
        )
    else:
        st.success(
            "✅ Customer retention is stable."
        )

    # -------------------------------
    # AI Insight
    # -------------------------------
    st.subheader("🧠 AI Customer Insights")

    best_segment = seg_count.sort_values(
        by='Count',
        ascending=False
    ).iloc[0]['Segment']

    st.info(
        f"👥 '{best_segment}' customers form the largest customer segment."
    )
# -------------------------------
# 🤖 Churn Prediction
# -------------------------------

with tab4:
    st.markdown("## 🤖 AI Churn Prediction Engine")
    st.markdown("---")

    st.info("""
    Adjust customer behavior parameters to predict churn probability.
    """)
    col1, col2, col3 = st.columns(3)

    recency = st.slider(
        "📅 Recency (Days Since Last Purchase)",
        0, 365, 50
    )

    frequency = st.slider(
        "🛒 Purchase Frequency",
        1, 50, 5
    )

    monetary = st.slider(
        "💰 Customer Spending",
        100, 10000, 1000
    )

    if st.button("🚀 Predict Customer Risk"):
        pred = model.predict([[recency, frequency, monetary]])
        if pred[0] == 1:
            st.error("""
            🚨 HIGH CHURN RISK DETECTED

            Recommended Actions:
            - Offer discounts
            - Personalized campaigns
            - Customer engagement strategies
            """)
        else:
            st.success("Low Risk Customer ✅")

# -------------------------------
# 🛒 Recommendations
# -------------------------------
with tab5:
    st.markdown("## 🛒 AI Product Recommendation Engine")
    st.markdown("---")

    st.success("""
    Discover frequently purchased product combinations using AI-driven market basket analysis.
    """)

    col1, col2 = st.columns(2)

    col1.metric(
        "🔗 Product Bundles",
        len(recommendations)
    )

    col2.metric(
        "📦 Recommendation Confidence",
        f"{recommendations['confidence'].mean():.2f}"
    )

    st.markdown("---")

    st.subheader("📊 Association Rules")
    st.dataframe(
        recommendations[
            ['antecedents','consequents','confidence','lift']
        ].head(20),
        use_container_width=True
    )

    rec = recommendations.copy()

    def convert_to_list(x):
        if isinstance(x, str):
            if "frozenset" in x:
                return list(eval(x))   # convert frozenset → list
            else:
                return [x]             # fallback
        elif isinstance(x, (set, frozenset)):
            return list(x)
        elif isinstance(x, list):
            return x
        else:
            return [x]

    # Apply conversion
    rec['antecedents'] = rec['antecedents'].apply(convert_to_list)
    rec['consequents'] = rec['consequents'].apply(convert_to_list)
    
    rec['bundle'] = rec['antecedents'] + rec['consequents']
    
    # Filters
    st.subheader("🔎 Filter Recommendations")

    col1, col2 = st.columns(2)
    min_conf = col1.slider("Minimum Confidence", 0.0, 1.0, 0.3)
    min_lift = col2.slider("Minimum Lift", 0.0, 5.0, 1.0)

    filtered = rec[
        (rec['confidence'] >= min_conf) & 
        (rec['lift'] >= min_lift)
    ]

    st.write(f"Total Rules Available: {len(filtered)}")

    base_df = filtered if not filtered.empty else rec

    # -------------------------------
    # 🔥 Trending Products
    # -------------------------------
    st.subheader("🔥 Top Trending Products")

    all_products = [item for sublist in base_df['antecedents'] for item in sublist]
    product_counts = pd.Series(all_products).value_counts().reset_index()
    product_counts.columns = ['Product', 'Count']

    st.dataframe(product_counts.head(10))

    fig = px.bar(
        product_counts.head(10),
        x='Count',
        y='Product',
        orientation='h',
        template="plotly_dark"
    )
    fig.update_layout(
        paper_bgcolor='#0E1117',
        plot_bgcolor='#0E1117',
        font=dict(color='white'),
        title_font=dict(size=20)
    )
    st.plotly_chart(fig, use_container_width=True)

    # -------------------------------
    # 🎯 Product Recommendation
    # -------------------------------
    st.subheader("🎯 Get Recommendations by Product")

    products = sorted(set(item for sublist in base_df['antecedents'] for item in sublist))

    if products:
        selected_product = st.selectbox("Select Product", products)

        result = base_df[
            base_df['antecedents'].apply(lambda x: selected_product in x)
        ]

        if not result.empty:
            for _, row in result.head(5).iterrows():
                st.markdown(f"""
                **If buys:** {", ".join(row['antecedents'])}  
                👉 **Recommend:** {", ".join(row['consequents'])}  
                Confidence: {row['confidence']:.2f} | Lift: {row['lift']:.2f}
                """)
                st.markdown("---")
    else:
        st.warning("No products available")

    # -------------------------------
    # 🛒 Frequently Bought Together
    # -------------------------------
    st.subheader("🛒 Frequently Bought Together")

    filtered = filtered.copy()
    filtered['bundle_tuple'] = filtered['bundle'].apply(tuple)

    bundles = filtered[['bundle_tuple','confidence','lift']].drop_duplicates()

    bundles = bundles.merge(
        filtered[['bundle_tuple','bundle']],
        on='bundle_tuple',
        how='left'
    )

    # Sort
    bundles = bundles.sort_values(by='lift', ascending=False)

    # -------------------------------
    # 🔍 Bundle Search
    # -------------------------------
    st.subheader("🔍 Find Bundles")

    all_items = sorted(set(item for sublist in filtered['bundle'] for item in sublist))

    if all_items:
        selected_item = st.selectbox("Choose Product", all_items)

        filtered_bundles = bundles[
            bundles['bundle'].apply(lambda x: selected_item in x)
        ]

        for _, row in filtered_bundles.head(5).iterrows():
            st.write(" + ".join(row['bundle']))

    # -------------------------------
    # 📊 Visualization
    # -------------------------------
    st.subheader("📊 Top Bundles")

    fig = px.bar(
        bundles.head(10),
        x='lift',
        y=bundles.head(10)['bundle'].apply(lambda x: " + ".join(x)),
        orientation='h',
        template="plotly_dark"
    )
    fig.update_layout(
        paper_bgcolor='#0E1117',
        plot_bgcolor='#0E1117',
        font=dict(color='white')
    )

    st.plotly_chart(fig, use_container_width=True)

    # -------------------------------
    # 📥 Download
    # -------------------------------
    st.subheader("📥 Download")

    st.download_button(
        "Download CSV",
        filtered.to_csv(index=False),
        "recommendations.csv"
    )
    
    with tab6:
        st.markdown("## 📊 Executive Business Insights")
        st.markdown("---")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "📈 Forecast Growth",
            f"{growth:.2f}%"
        )

        col2.metric(
            "⚠️ Churn Customers",
            len(high_risk)
        )

        col3.metric(
            "🔥 Best Category",
            best_category
        )

        st.markdown("---")

        # -------------------------------
        # Top Selling Categories
        # -------------------------------
        st.subheader("🏆 Top Selling Categories")

        fig_cat = px.bar(
            sales_summary,
            x='Category',
            y='Sales',
            color='Sales',
            title="Top Selling Categories",
            template="plotly_dark"
        )

        fig_cat.update_layout(
            paper_bgcolor='#0E1117',
            plot_bgcolor='#0E1117',
            font=dict(color='white'),
            title_font=dict(size=20)
        )

        st.plotly_chart(
            fig_cat,
            use_container_width=True,
            key="top_category_chart"
        )

        # -------------------------------
        # Top Selling Products
        # -------------------------------
        st.subheader("📦 Top Selling Products")

        top_products = product_summary.head(10)

        fig_prod = px.bar(
            top_products,
            x='Product',
            y='Total_Quantity_Sold',
            color='Total_Quantity_Sold',
            title="Best Performing Products",
            template="plotly_dark"
        )

        fig_prod.update_layout(
            paper_bgcolor='#0E1117',
            plot_bgcolor='#0E1117',
            font=dict(color='white'),
            title_font=dict(size=20),
            xaxis_tickangle=-45
        )

        st.plotly_chart(
            fig_prod,
            use_container_width=True,
            key="top_products_chart"
        )

# -------------------------------
# 🧠 What-If Analysis
# -------------------------------
with tab7:

    st.markdown("## 🧠 AI Business Simulation Lab")
    st.markdown("---")

    st.info("""
    Simulate strategic business decisions and evaluate their impact on future revenue and profitability.
    """) 

    # -------------------------------
    # User Inputs
    # -------------------------------
    discount_change = st.slider(
        "Increase Discount (%)",
        0, 50, 10
    )

    marketing_growth = st.slider(
        "Increase Marketing Impact (%)",
        0, 100, 20
    )

    customer_growth = st.slider(
        "Increase Customer Base (%)",
        0, 100, 15
    )

    # -------------------------------
    # Current Metrics
    # -------------------------------
    current_sales = filtered_df['Sales'].sum()
    current_profit = filtered_df['Profit'].sum()

    # -------------------------------
    # Simulated Logic
    # -------------------------------

    # Sales increase assumptions
    predicted_sales = current_sales * (
        1
        + (marketing_growth * 0.01)
        + (customer_growth * 0.005)
    )

    # Profit decreases if discount increases
    predicted_profit = current_profit * (
        1
        - (discount_change * 0.01)
        + (marketing_growth * 0.003)
    )

    # -------------------------------
    # Results
    # -------------------------------
    st.subheader("📊 Predicted Business Impact")

    col1, col2 = st.columns(2)

    col1.metric(
        "Predicted Revenue",
        f"{predicted_sales:,.0f}"
    )

    col2.metric(
        "Predicted Profit",
        f"{predicted_profit:,.0f}"
    )

    # -------------------------------
    # AI Recommendations
    # -------------------------------
    st.subheader("🤖 AI Decision Suggestions")

    if discount_change > 30:
        st.warning("⚠️ Heavy discounts may reduce profitability significantly.")

    if marketing_growth > 50:
        st.success("📈 Increased marketing can strongly improve sales growth.")

    if customer_growth > 40:
        st.success("🔥 Expanding customer acquisition may increase long-term revenue.")

    if predicted_profit < current_profit:
        st.error("🚨 Predicted profit is lower than current profit.")

    else:
        st.success("✅ Business strategy may improve profitability.")

    # -------------------------------
    # Visualization
    # -------------------------------
    comparison_df = pd.DataFrame({
        'Metric': ['Current Revenue', 'Predicted Revenue',
                   'Current Profit', 'Predicted Profit'],
        'Value': [current_sales, predicted_sales,
                  current_profit, predicted_profit]
    })

    fig = px.bar(
        comparison_df,
        x='Metric',
        y='Value',
        title="Current vs Predicted Business Performance",
        template="plotly_dark"
    )
    fig.update_layout(
        paper_bgcolor='#0E1117',
        plot_bgcolor='#0E1117',
        font=dict(color='white')
    )

    st.plotly_chart(fig, use_container_width=True)

# -------------------------------
# 🤖 AI Business Chatbot
# -------------------------------
with tab8:

    st.title("🤖 AI Business Assistant")
    st.write("Ask business questions and get AI-driven answers.")

    query = st.text_input(
        "💬 Ask Business Question",
        placeholder="Example: Why is profit decreasing?"
    )
    st.markdown("""
    ### 💡 Suggested Questions

    - Which region has highest sales?
    - Why is profit low?
    - Which products perform best?
    - Show forecast insights
    - Explain customer churn risk
    """)

    if query:

        import matplotlib.pyplot as plt

    
        total_sales = filtered_df['Sales'].sum()
        total_profit = filtered_df['Profit'].sum()

        category_sales = (
            filtered_df.groupby('Category')['Sales']
            .sum()
            .sort_values(ascending=False)
    )

        top_category = category_sales.idxmax()

        # -------------------------------
        # 🧠 CHOOSE CHART TYPE
        # -------------------------------
        chart_type = choose_chart(query)

        fig, ax = plt.subplots()

        # -------------------------------
        # 📊 BAR CHART
        # -------------------------------
        if chart_type == "bar":
            category_sales.plot(kind="bar", ax=ax)
            ax.set_title("Category-wise Sales")
            ax.set_ylabel("Sales")

        # -------------------------------
        # 📈 LINE CHART
        # -------------------------------
        elif chart_type == "line":
            if "Date" in filtered_df.columns:
                time_data = filtered_df.groupby("Date")["Sales"].sum()
                time_data.plot(kind="line", ax=ax)
                ax.set_title("Sales Trend Over Time")
            else:
                category_sales.plot(kind="bar", ax=ax)

        # -------------------------------
        # 🥧 PIE CHART
        # -------------------------------
        elif chart_type == "pie":
            category_sales.plot(kind="pie", ax=ax, autopct="%1.1f%%")
            ax.set_ylabel("")
            ax.set_title("Sales Distribution")

        st.pyplot(fig)

        # -------------------------------
        # 🧠 AI PROMPT (Chart + Business Context)
        # -------------------------------
        prompt = f"""
        You are an expert Business Intelligence Analyst.

        BUSINESS DATA:
        - Total Sales: {total_sales}
        - Total Profit: {total_profit}
        - Top Category: {top_category}

        CATEGORY SALES:
        {category_sales.to_string()}

        USER QUESTION:
        {query}

        CHART TYPE USED:
        {chart_type}

        TASK:
        1. Explain what the chart shows
        2. Identify key insights
        3. Give business recommendations
        """

        # -------------------------------
        # 🤖 AI RESPONSE
        # -------------------------------
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )

            st.subheader("🧠 AI Insights")
            st.write(response.text)

        except Exception as e:
            st.error(f"Error: {e}")