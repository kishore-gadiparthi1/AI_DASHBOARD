
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Dashboard", layout="wide")

df = pd.read_csv("sales.csv")

st.title("📊 Supermarket Sales Dashboard")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Revenue",
    f"${df['Total'].sum():,.2f}"
)

col2.metric(
    "Quantity",
    int(df['Quantity'].sum())
)

col3.metric(
    "Rating",
    round(df['Rating'].mean(),2)
)

revenue = (
    df.groupby("Product line")["Total"]
    .sum()
    .reset_index()
)

fig = px.bar(
    revenue,
    x="Product line",
    y="Total",
    title="Revenue by Product Line"
)

st.plotly_chart(fig, use_container_width=True)
