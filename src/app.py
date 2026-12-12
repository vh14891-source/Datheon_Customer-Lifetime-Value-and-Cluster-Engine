import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Customer Segmentation Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("Customer Segmentation & CLV Prediction")
st.write("AI-Based Customer Analytics Dashboard")

rfm = pd.read_csv("output/rfm_data.csv", index_col=0)
segments = pd.read_csv("output/customer_segments.csv", index_col=0)
clv = pd.read_csv("output/customer_clv_predictions.csv")

rfm["Cluster"] = segments["Cluster"]

total_customers = len(rfm)
total_segments = rfm["Cluster"].nunique()
total_revenue = rfm["Monetary"].sum()

col1, col2, col3 = st.columns(3)

col1.metric("Total Customers", total_customers)
col2.metric("Customer Segments", total_segments)
col3.metric("Total Revenue", f"£{total_revenue:,.2f}")

st.subheader("Customer Distribution")

cluster_counts = rfm["Cluster"].value_counts().reset_index()
cluster_counts.columns = ["Cluster", "Customers"]

fig = px.bar(
    cluster_counts,
    x="Cluster",
    y="Customers",
    title="Customers by Segment"
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("Customer Spending Analysis")

fig2 = px.box(
    rfm,
    x="Cluster",
    y="Monetary",
    title="Spending Distribution by Cluster"
)

st.plotly_chart(fig2, use_container_width=True)

st.subheader("Customer Lifetime Value Prediction")

st.dataframe(clv.head(20), use_container_width=True)

st.success("Customer Analytics Dashboard Loaded Successfully!")