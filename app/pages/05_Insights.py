import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="Insights", layout="wide")
st.title("Automated Insights & Suggested Experiments")

@st.cache_data
def load_data():
    DATA_PATH = Path(__file__).parent.parent / "data"
    try:
        df = pd.read_csv(DATA_PATH / "combined.csv", parse_dates=["TransactionDate","EnrollmentDate"])
        ad = pd.read_csv(DATA_PATH / "ad_budget.csv")
    except Exception as e:
        st.error(f"Can't load combined.csv or ad_budget.csv from {DATA_PATH}: {e}")
        st.stop()
    return df, ad

df, ad = load_data()

st.subheader("Top Insights (automated, sample)")
total_sales = df["TotalAmount"].sum()
unique_cust = df["CustomerID"].nunique()
avg_basket = df["TotalAmount"].mean()
st.metric("Total Sales (AED)", f"{total_sales:,.2f}")
st.metric("Unique Customers", unique_cust)
st.metric("Average Basket (AED)", f"{avg_basket:,.2f}")

st.markdown("""**Quick experiments to run**:\n1. A/B test personalized coupons for Bronze vs Silver members to measure uplift in repeat visits.\n2. Pilot increased Social spend for one month and measure incremental sales lift in promoted product categories.\n3. Run churn prediction on loyalty members with low recency and low points.\n""")

st.subheader("Suggested next-steps for analytics team")
st.write("- Build an ROI dashboard linking campaign spend by channel to incremental sales (use control vs test stores).\n- Prepare cohort analysis on enrollment month vs retention and spend.")