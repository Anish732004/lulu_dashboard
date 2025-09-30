import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Transactions", layout="wide")
st.title("Transactions — Filters, Table & Trends")

@st.cache_data
def load_data():
    DATA_PATH = Path(__file__).parent.parent / "data"
    fp = DATA_PATH / "transactions.csv"
    try:
        df = pd.read_csv(fp, parse_dates=["TransactionDate"])
    except Exception as e:
        st.error(f"Can't load transactions.csv from {fp}: {e}")
        st.stop()
    return df

df = load_data()

st.sidebar.header("Filters")
stores = ["All"] + sorted(df["StoreID"].unique().tolist())
store = st.sidebar.selectbox("Store", stores)
cats = ["All"] + sorted(df["ProductCategory"].unique().tolist())
pcat = st.sidebar.selectbox("Product Category", cats)
methods = ["All"] + sorted(df["PaymentMethod"].unique().tolist())
pm = st.sidebar.selectbox("Payment Method", methods)
date_range = st.sidebar.date_input("Date range", [df["TransactionDate"].min(), df["TransactionDate"].max()])

mask = (df["TransactionDate"] >= pd.to_datetime(date_range[0])) & (df["TransactionDate"] <= pd.to_datetime(date_range[1]))
if store != "All": mask &= (df["StoreID"]==store)
if pcat != "All": mask &= (df["ProductCategory"]==pcat)
if pm != "All": mask &= (df["PaymentMethod"]==pm)
filtered = df[mask]

st.metric("Transactions Count", len(filtered))
st.metric("Total Sales (AED)", f"{filtered['TotalAmount'].sum():,.2f}")

col1, col2 = st.columns(2)
with col1:
    st.subheader("Sales by Category")
    s = filtered.groupby("ProductCategory", as_index=False)["TotalAmount"].sum().sort_values("TotalAmount", ascending=False)
    fig = px.bar(s, x="ProductCategory", y="TotalAmount", labels={"TotalAmount":"Sales (AED)"})
    st.plotly_chart(fig, use_container_width=True)
with col2:
    st.subheader("Sales Trend (by Date)")
    t = filtered.groupby("TransactionDate", as_index=False)["TotalAmount"].sum()
    fig2 = px.line(t, x="TransactionDate", y="TotalAmount", labels={"TotalAmount":"Sales (AED)"})
    st.plotly_chart(fig2, use_container_width=True)

st.subheader("Transactions Table")
st.dataframe(filtered.sort_values("TransactionDate", ascending=False).reset_index(drop=True))