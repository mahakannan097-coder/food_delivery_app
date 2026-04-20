import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression

# Page config
st.set_page_config(page_title="Food Delivery Dashboard", layout="wide")

# Load data
df = pd.read_csv("food_delivery_data.csv")

# Create delivery time column
df["delivery_minutes"] = (
    pd.to_datetime(df["delivery_time"]) - pd.to_datetime(df["order_time"])
).dt.total_seconds() / 60

# Title
st.title("🍔 Food Delivery Analytics Dashboard")

# Sidebar Filters
st.sidebar.header("🔍 Filters")

restaurant = st.sidebar.multiselect(
    "Select Restaurant",
    df["restaurant"].unique(),
    default=df["restaurant"].unique()
)

payment = st.sidebar.multiselect(
    "Payment Method",
    df["payment_method"].unique(),
    default=df["payment_method"].unique()
)

# Apply filters
df_filtered = df[
    (df["restaurant"].isin(restaurant)) &
    (df["payment_method"].isin(payment))
]

# Metrics
st.subheader("📊 Key Metrics")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Orders", len(df_filtered))
col2.metric("Avg Order Value", f"₹ {round(df_filtered['order_value'].mean(), 2)}")
col3.metric("Avg Rating", round(df_filtered["rating"].mean(), 2))
col4.metric("Avg Delivery Time", f"{round(df_filtered['delivery_minutes'].mean(), 2)} min")

# Charts
st.subheader("📈 Insights")

col1, col2 = st.columns(2)

with col1:
    st.write("🏪 Orders by Restaurant")
    st.bar_chart(df_filtered["restaurant"].value_counts())

with col2:
    st.write("⭐ Ratings Distribution")
    st.bar_chart(df_filtered["rating"].value_counts())

# Train ML Model
df_ml = df.copy()

# Convert categorical to numeric
df_ml = pd.get_dummies(df_ml, columns=["food_type", "payment_method"], drop_first=True)

# Features and target
X = df_ml.drop(columns=["delivery_minutes", "order_id", "customer_id", "restaurant", "city", "order_time", "delivery_time"])
y = df_ml["delivery_minutes"]

# Train model
model = LinearRegression()
model.fit(X, y)

# Prediction Section
st.subheader("🤖 Predict Delivery Time")

col1, col2 = st.columns(2)

order_value = col1.number_input("Order Value", min_value=50, max_value=1000, value=300)
rating = col2.slider("Rating", 1, 5, 4)

food_type = st.selectbox("Food Type", df["food_type"].unique())
payment_method = st.selectbox("Payment Method", df["payment_method"].unique())

# Prepare input
input_data = pd.DataFrame({
    "order_value": [order_value],
    "rating": [rating]
})

# One-hot encoding manually
for col in X.columns:
    if col.startswith("food_type_"):
        input_data[col] = 1 if col == f"food_type_{food_type}" else 0
    elif col.startswith("payment_method_"):
        input_data[col] = 1 if col == f"payment_method_{payment_method}" else 0

# Ensure same columns
input_data = input_data.reindex(columns=X.columns, fill_value=0)

# Predict
if st.button("Predict"):
    prediction = model.predict(input_data)[0]
    st.success(f"Estimated Delivery Time: {round(prediction, 2)} minutes")

# Show Data
st.subheader("📋 Dataset")
st.dataframe(df_filtered)