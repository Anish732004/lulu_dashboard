import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Customers", layout="wide")
st.title("Customers & Demographics")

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
cust = df.drop_duplicates("CustomerID")[["CustomerID","Age","Gender","City","IncomeBracket","Segment","Tier","PointsBalance","IsActive"]]

st.subheader("Customer Snapshot")
st.dataframe(cust.sample(min(20,len(cust))).reset_index(drop=True))

col1, col2 = st.columns(2)
with col1:
    st.subheader("Age Distribution")
    fig = px.histogram(cust, x="Age", nbins=10)
    st.plotly_chart(fig, use_container_width=True)
with col2:
    st.subheader("Segments & Income")
    seg = cust.groupby(["Segment","IncomeBracket"]).size().reset_index(name="count")
    fig3 = px.sunburst(seg, path=["Segment","IncomeBracket"], values="count")
    st.plotly_chart(fig3, use_container_width=True)

st.subheader("Top Questions to Explore")
st.markdown("""- Which customer segments drive the highest average basket value?
- Are high tier loyalty members increasing frequency or average spend?
- Which cities show the highest growth in customer count over time?""")