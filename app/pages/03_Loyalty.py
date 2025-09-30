import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Loyalty", layout="wide")
st.title("Loyalty Program — Tiers & Points")

@st.cache_data
def load_data():
    DATA_PATH = Path(__file__).parent.parent / "data"
    fp = DATA_PATH / "combined.csv"
    try:
        df = pd.read_csv(fp, parse_dates=["TransactionDate","EnrollmentDate"])
    except Exception as e:
        st.error(f"Can't load combined.csv from {fp}: {e}")
        st.stop()
    return df

df = load_data()
cust = df.drop_duplicates("CustomerID")[["CustomerID","Tier","PointsBalance","IsActive"]]

st.subheader("Tier counts & Points distribution")
st.write(cust["Tier"].value_counts())
fig = px.histogram(cust, x="PointsBalance", nbins=20)
st.plotly_chart(fig, use_container_width=True)

st.subheader("Tier vs Average Spend")
spend = df.groupby("Tier", as_index=False)["TotalAmount"].mean().dropna().sort_values("TotalAmount", ascending=False)
if not spend.empty:
    fig2 = px.bar(spend, x="Tier", y="TotalAmount", labels={"TotalAmount":"Avg Basket (AED)"})
    st.plotly_chart(fig2, use_container_width=True)
else:
    st.info("No spend data matched tiers in this sample dataset.")

st.markdown("""**Suggested actions:**\n- Target Silver members nearing Gold threshold with personalized offers.\n- Re-engage inactive loyalty members with winback coupons.""")