import streamlit as st
import pandas as pd

# Page config
st.set_page_config(page_title="Food Delivery Dashboard", layout="wide")

# Load data
df = pd.read_csv("food_delivery_data.csv")

# Title
st.title("🍔 Food Delivery Dashboard")

# Sidebar filter
st.sidebar.header("Filter Data")
restaurant = st.sidebar.selectbox("Select Restaurant", ["All"] + list(df["restaurant"].unique()))

if restaurant != "All":
    df = df[df["restaurant"] == restaurant]

# Show dataset
st.subheader("📊 Dataset")
st.dataframe(df)

# Metrics
st.subheader("📈 Key Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Total Orders", len(df))
col2.metric("Average Order Value", round(df["order_value"].mean(), 2))
col3.metric("Average Rating", round(df["rating"].mean(), 2))

# Charts
st.subheader("📊 Visualizations")

st.write("Orders by Restaurant")
st.bar_chart(df["restaurant"].value_counts())

st.write("Ratings Distribution")
st.bar_chart(df["rating"].value_counts())

# Delivery time calculation
df["delivery_minutes"] = (
    pd.to_datetime(df["delivery_time"]) - pd.to_datetime(df["order_time"])
).dt.total_seconds() / 60

st.write("Delivery Time (minutes)")
st.subheader("⏱ Delivery Time")
st.write("Average Delivery Time:", round(df["delivery_minutes"].mean(), 2), "minutes")

st.line_chart(df["delivery_minutes"]) 
st.subheader("🍽 Food Type Distribution")
st.bar_chart(df["food_type"].value_counts())