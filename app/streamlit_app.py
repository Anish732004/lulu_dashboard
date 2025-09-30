import streamlit as st
st.set_page_config(page_title="LuLu Hypermarkets — Insights", layout="wide")
st.title("LuLu Hypermarkets — Executive Dashboard")
st.markdown("""This multi-page dashboard (Streamlit) contains:
- Transactions
- Customers & Demographics
- Loyalty Program analysis
- Advertising budgets vs Sales
- Insights & suggested questions for the business team
\nIf the app shows a missing-file error, make sure the `app/data` folder is present and contains the CSVs.""")
st.write("Use the left menu to navigate pages.")