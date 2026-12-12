
import streamlit as st
import pandas as pd
import plotly.express as px

# Page Configuration
st.set_page_config(
    page_title="Customer Segmentation Dashboard",
    page_icon="📊",
    layout="wide"
)

# Dashboard Title
st.title("Customer Segmentation & CLV Prediction")
st.write("AI-Based Customer Analytics Dashboard")

# Load Dataset
rfm = pd.read_csv("output/rfm_data.csv", index_col=0)
segments = pd.read_csv("output/customer_segments.csv", index_col=0)
clv = pd.read_csv("output/customer_clv_predictions.csv")

# Add Cluster Information
rfm["Cluster"] = segments["Cluster"]

# KPI Calculations
total_customers = len(rfm)
total_segments = rfm["Cluster"].nunique()
total_revenue = rfm["Monetary"].sum()

# Display KPIs
col1, col2, col3 = st.columns(3)

col1.metric("Total Customers", total_customers)
col2.metric("Customer Segments", total_segments)
col3.metric("Total Revenue", f"£{total_revenue:,.2f}")

st.divider()

# Interactive Customer Segment Exploration
st.header("Customer Segment Exploration")

cluster_options = ["All"] + sorted(rfm["Cluster"].unique().tolist())

selected_cluster = st.selectbox(
    "Select Customer Segment",
    cluster_options
)

if selected_cluster == "All":
    filtered_rfm = rfm.copy()
else:
    filtered_rfm = rfm[rfm["Cluster"] == selected_cluster]

st.metric("Customers in Selected Segment", len(filtered_rfm))

# Customer Distribution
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

# Segment Profile
st.subheader("Segment Profile")

segment_profile = filtered_rfm[
    ["Recency", "Frequency", "Monetary"]
].mean().reset_index()

segment_profile.columns = ["Metric", "Average Value"]

st.dataframe(segment_profile, use_container_width=True)

# Customer Spending Analysis
st.subheader("Customer Spending Analysis")

fig2 = px.box(
    filtered_rfm,
    x="Cluster",
    y="Monetary",
    title="Spending Distribution by Selected Segment"
)

st.plotly_chart(fig2, use_container_width=True)

# Individual Customer Explorer
st.subheader("Individual Customer Explorer")

customer_data = filtered_rfm.reset_index()

st.dataframe(
    customer_data,
    use_container_width=True
)

# CLV Prediction
st.header("Customer Lifetime Value Prediction")

st.dataframe(
    clv.head(20),
    use_container_width=True
)

# Final Message
st.success("Customer Analytics Dashboard Loaded Successfully!")