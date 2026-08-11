import streamlit as st
import pandas as pd
import joblib

# -----------------------------------
# PAGE SETTINGS
# -----------------------------------
st.set_page_config(
    page_title="Customer Segmentation",
    page_icon="🛍️",
    layout="wide"
)

# Load Model
model = joblib.load('Customer Segmentation Model.pkl')

# -----------------------------------
# HEADER
# -----------------------------------
st.title("🛍️ Customer Segmentation App")
st.markdown(
    "Predict which **customer segment** a customer belongs to based on their income and spending behaviour."
)

st.divider()

# -----------------------------------
# TWO COLUMN LAYOUT
# -----------------------------------

col1, col2 = st.columns([1,1])

with col1:
    st.subheader("Customer Information")

    income = st.slider(
        "Annual Income (k$)",
        min_value=10,
        max_value=150,
        value=50
    )

    spending = st.slider(
        "Spending Score (1-100)",
        min_value=1,
        max_value=100,
        value=50
    )

with col2:

    st.subheader("Customer Summary")

    st.metric("Annual Income", f"${income}k")
    st.metric("Spending Score", spending)

st.divider()

# -----------------------------------
# PREDICTION
# -----------------------------------

if st.button("Find Customer Segment", use_container_width=True):

    data = pd.DataFrame({
        "Annual Income (k$)": [income],
        "Spending Score (1-100)": [spending]
    })

    cluster = model.predict(data)[0]

    st.success(f"Customer belongs to **Cluster {cluster}**")

    descriptions = {
        0: "💎 Premium Customers",
        1: "💰 High Income - Low Spending",
        2: "🛒 Average Customers",
        3: "🎯 Young High Spenders",
        4: "📉 Low Income Customers"
    }

    if cluster in descriptions:
        st.info(descriptions[cluster])