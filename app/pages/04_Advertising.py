import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Advertising", layout="wide")
st.title("Advertising — Budget Categories & Sales Impact")

@st.cache_data
def load_data():
    DATA_PATH = Path(__file__).parent.parent / "data"
    ad_fp = DATA_PATH / "ad_budget.csv"
    trans_fp = DATA_PATH / "transactions.csv"
    try:
        ad = pd.read_csv(ad_fp)
        trans = pd.read_csv(trans_fp, parse_dates=["TransactionDate"])
    except Exception as e:
        st.error(f"Can't load ad_budget.csv or transactions.csv from {DATA_PATH}: {e}")
        st.stop()
    return ad, trans

ad, trans = load_data()

st.subheader("Ad Budget by Channel (sample months)")
st.dataframe(ad.head())

sales_by_ad = trans.groupby("AdChannel", as_index=False)["TotalAmount"].sum().sort_values("TotalAmount", ascending=False)
fig = px.bar(sales_by_ad, x="AdChannel", y="TotalAmount", labels={"TotalAmount":"Sales (AED)"})
st.plotly_chart(fig, use_container_width=True)

st.subheader("Ad Budget vs Sales (by channel)")
budget_agg = ad.groupby("AdChannel", as_index=False)["AdBudgetAmount"].sum().sort_values("AdBudgetAmount", ascending=False)
merged = budget_agg.merge(sales_by_ad, on="AdChannel", how="left").fillna(0)
fig2 = px.scatter(merged, x="AdBudgetAmount", y="TotalAmount", hover_data=["AdChannel"], size="TotalAmount")
st.plotly_chart(fig2, use_container_width=True)

st.markdown("""**Key business questions:**\n- Which channels give the best ROI (sales per budget AED)?\n- Are Low/Medium/High budget categories aligned with actual sales uplift?""")