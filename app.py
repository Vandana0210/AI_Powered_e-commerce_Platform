import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ==========================
# PAGE CONFIGURATION
# ==========================

st.set_page_config(
    page_title="Customer Intelligence Platform",
    layout="wide"
)

st.title("🛒 Customer Intelligence Platform")

# ==========================
# LOAD DATA
# ==========================

df = pd.read_csv("cleaned_online_retail.csv")
segments = pd.read_csv("customer_segments.csv")
churn = pd.read_csv("customer_churn_predictions.csv")

# ==========================
# SIDEBAR
# ==========================

page = st.sidebar.selectbox(
    "Navigation",
    [
        "Overview",
        "EDA",
        "Segmentation",
        "Churn"
    ]
)

# ==========================
# OVERVIEW PAGE
# ==========================

if page == "Overview":

    revenue = df["Revenue"].sum()
    customers = df["CustomerID"].nunique()
    orders = df["InvoiceNo"].nunique()
    avg_order = revenue / orders

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Revenue", f"{revenue:,.0f}")
    c2.metric("Customers", customers)
    c3.metric("Orders", orders)
    c4.metric("Avg Order Value", f"{avg_order:.2f}")

    st.subheader("Dataset Preview")
    st.dataframe(df.head())

# ==========================
# EDA PAGE
# ==========================

elif page == "EDA":

    st.header("📈 Sales Analysis")

    top_products = (
        df.groupby("Description")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    fig, ax = plt.subplots(figsize=(10, 5))

    top_products.plot(
        kind="bar",
        ax=ax
    )

    ax.set_xlabel("Products")
    ax.set_ylabel("Revenue")
    ax.set_title("Top 10 Products by Revenue")

    st.pyplot(fig)
    
# ==========================
# SEGMENTATION PAGE
# ==========================

elif page == "Segmentation":

    st.header("👥 Customer Segmentation")

    st.subheader("Segment Dataset")

    st.dataframe(segments.head(20))

    # CHANGE THIS COLUMN NAME IF NECESSARY
    segment_column = "Cluster"

    if segment_column in segments.columns:

        st.subheader("Customer Segment Distribution")

        segment_counts = (
            segments[segment_column]
            .value_counts()
        )

        fig, ax = plt.subplots(figsize=(8, 8))

        ax.pie(
            segment_counts,
            labels=segment_counts.index,
            autopct="%1.1f%%"
        )

        ax.set_title("Customer Segment Distribution")

        st.pyplot(fig)

    else:

        st.warning(
            f"Column '{segment_column}' not found."
        )
        
# ==========================
# CHURN PAGE
# ==========================

elif page == "Churn":

    st.header("⚠️ Churn Prediction")

    if "Churn_Probability" in churn.columns:

        high_risk = churn[
            churn["Churn_Probability"] > 0.8
        ]

        st.metric(
            "High Risk Customers",
            len(high_risk)
        )

        st.dataframe(high_risk.head(20))

    else:

        st.warning(
            "Column 'Churn_Probability' not found in the dataset."
        )

        st.dataframe(churn.head(20))
        