# AI-Driven Business Intelligence System

An interactive business intelligence application built with **Python** and **Streamlit**. It combines retail sales analytics with forecasting, customer segmentation, churn-risk classification, product association analysis, scenario simulation, and a conversational AI feature.

## Project Overview

Retail transaction data can be difficult to turn into clear business decisions when analysis is spread across separate files and scripts. This project brings key analyses into one Streamlit application so users can explore business performance and customer behavior from a single interface.

The system uses the Superstore dataset for sales and customer analysis, and a separate Online Retail dataset for product association analysis.

## Features

- **Sales Analysis:** Explore sales and profit trends, category performance, regional results, and top customers.
- **Sales Forecasting:** View a sales forecast generated from historical sales data using Prophet.
- **Customer Analytics:** Review customer metrics and RFM-based customer segments.
- **Churn-Risk Prediction:** Estimate a customer’s churn-risk class using an XGBoost classification prototype.
- **Product Recommendations:** Explore products that frequently appear together in transactions using association rules.
- **Combined Insights:** View selected business indicators and findings together.
- **What-If Analysis:** Adjust assumptions such as discount, marketing impact, and customer-base growth to explore scenarios.
- **AI Chatbot:** A conversational interface intended to help users ask business-related questions.

## Data

### Superstore dataset

The main dataset contains retail order and customer information, including fields such as:

- Order and ship dates
- Customer and product details
- Category and region
- Sales, quantity, discount, and profit

The project derives additional features such as calendar fields, profit margin, revenue per order, and customer-level RFM metrics.

### Online Retail dataset

A separate Online Retail dataset is used for market-basket analysis. Transaction identifiers, product descriptions, and quantities are used to construct baskets of products purchased together.

> Use datasets only in accordance with their original license and terms. Do not include private or customer-identifying information in a public repository.

## Machine Learning and Analytics

| Method | Purpose |
|---|---|
| **Prophet** | Forecasts future sales from historical sales totals. |
| **K-Means clustering** | Groups customers using Recency, Frequency, and Monetary value (RFM) metrics. |
| **XGBoost classifier** | Produces a churn-risk classification from customer features. |
| **FP-Growth and association rules** | Finds frequently co-purchased products and generates rules using measures such as support, confidence, and lift. |

### Important modeling note

The current churn workflow derives its churn label from a recency threshold and then uses recency as an input feature. This makes the model a **churn-risk prototype**, not an independently validated churn prediction system. A stronger version should use a separately defined outcome and evaluate performance on held-out data.

The What-If Analysis tab is a **scenario simulator**. Its outputs should be interpreted as results under selected assumptions, not as proof that a business action will cause a specific outcome.

## Technology Stack

- Python
- Streamlit
- Pandas
- Scikit-learn
- XGBoost
- Prophet
- mlxtend
- Joblib
- Matplotlib / Plotly, where used by the application
- Google Gemini API for the chatbot feature

## Project Structure

```text
AI-Business-Intelligence-System/
├── app.py
├── data/
│   ├── cleaned_superstore.csv
│   └── online_retail.csv
├── models/
│   └── churn_xgb.pkl
├── src/
│   ├── feature_engineering.py
│   ├── rfm_segmentation.py
│   ├── churn_model_xgboost.py
│   ├── Sales_Forecasting.py
│   ├── recommendation_system.py
│   └── data_mart.py
├── utils/
│   └── data_loader.py
├── notebooks/
│   └── EDA.ipynb
├── requirements.txt
└── README.md
```

*Adjust this tree to match the exact filenames and folders in the current repository. Generated CSV files and model artifacts may be created by the pipeline rather than committed to Git.*

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/msghanwat/AI-Business-Intelligence-System.git
cd AI-Business-Intelligence-System
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

On Windows:

```bash
.venv\Scripts\activate
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the chatbot API key

If the chatbot uses the Gemini API, store the key in an environment variable or Streamlit secrets. **Do not hard-code API keys in source files or commit them to GitHub.**

For Streamlit secrets, create `.streamlit/secrets.toml` locally:

```toml
GEMINI_API_KEY = "your_api_key_here"
```

Add the secrets file to `.gitignore` and read the key from the app’s secrets configuration.

### 5. Run the Streamlit app

```bash
streamlit run app.py
```

The app should open in your browser. Ensure the required datasets and generated model/data files are available at the paths expected by the application.

## Workflow

1. Load and prepare the retail data.
2. Generate additional business and date features.
3. Calculate customer-level RFM metrics and create customer segments.
4. Train or load the churn-risk classifier.
5. Generate the sales forecast.
6. Build product association rules from the Online Retail transactions.
7. Load the resulting data and models into the Streamlit application.
8. Explore the analyses and scenarios through the app’s tabs.

## Limitations and Future Improvements

- Evaluate the churn model using a separately defined churn outcome, train/test separation, and suitable classification metrics.
- Validate forecast performance against a held-out time period and compare it with a baseline.
- Make the chatbot’s supported data sources and response limitations clear to users.
- Add automated tests, data validation, and reproducible model-training steps.
- Keep API keys, credentials, and private datasets out of the public repository.

## Author

**Mitesh Ghanwat**

[GitHub Repository](https://github.com/msghanwat/AI-Business-Intelligence-System)
