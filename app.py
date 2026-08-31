import streamlit as st
import pandas as pd
import plotly.express as px

# =========================
# PAGE CONFIGURATION
# =========================

st.set_page_config(
    page_title="Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

# Dashboard title
st.title("📊 Supermarket Sales Dashboard")
st.write("Sales Performance Analysis")

# =========================
# LOAD DATASET
# =========================

df = pd.read_csv("SuperMarket Analysis.csv")

# =========================
# SALES KPIs
# =========================

st.subheader("📈 Sales KPIs")

total_sales = df['Sales'].sum()
average_transaction = df['Sales'].mean()
total_quantity = df['Quantity'].sum()
total_gross_income = df['gross income'].sum()
average_rating = df['Rating'].mean()

# Create KPI columns
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric(
        label="Total Sales",
        value=f"{total_sales:,.2f}"
    )

with col2:
    st.metric(
        label="Average Transaction",
        value=f"{average_transaction:,.2f}"
    )

with col3:
    st.metric(
        label="Total Quantity",
        value=f"{total_quantity:,}"
    )

with col4:
    st.metric(
        label="Gross Income",
        value=f"{total_gross_income:,.2f}"
    )

with col5:
    st.metric(
        label="Average Rating",
        value=f"{average_rating:.2f}"
    )


# =========================
# GRAPHS
# =========================

st.subheader("📊 Sales Visualizations")

# Create two columns for charts
chart1, chart2 = st.columns(2)

# -------------------------
# GRAPH 1: SALES BY PRODUCT LINE
# -------------------------

with chart1:

    sales_product = (
        df.groupby("Product line")["Sales"]
        .sum()
        .reset_index()
    )

    fig1 = px.bar(
        sales_product,
        x="Product line",
        y="Sales", 
        title="Total Sales by Product Line"
    )

    st.plotly_chart(fig1, use_container_width=True)


# -------------------------
# GRAPH 2: SALES BY BRANCH
# -------------------------

with chart2:

    sales_branch = (
        df.groupby("Branch")["Sales"]
        .sum()
        .reset_index()
    )

    fig2 = px.pie(
        sales_branch,
        names="Branch",
        values="Sales", 
        title="Sales Distribution by Branch"
    )

    st.plotly_chart(fig2, use_container_width=True)


# =========================
# MORE GRAPHS
# =========================

chart3, chart4 = st.columns(2)

# -------------------------
# GRAPH 3: SALES BY GENDER
# -------------------------

with chart3:

    sales_gender = (
        df.groupby("Gender")["Sales"]
        .sum()
        .reset_index()
    )

    fig3 = px.bar(
        sales_gender,
        x="Gender",
        y="Sales", 
        title="Total Sales by Gender"
    )

    st.plotly_chart(fig3, use_container_width=True)


# -------------------------
# GRAPH 4: PAYMENT METHOD
# -------------------------

with chart4:

    payment_count = (
        df["Payment"]
        .value_counts()
        .reset_index()
    )

    payment_count.columns = ["Payment", "Count"]

    fig4 = px.pie(
        payment_count,
        names="Payment",
        values="Count", 
        title="Payment Method Distribution"
    )

    st.plotly_chart(fig4, use_container_width=True)


# =========================
# DATASET PREVIEW
# =========================

st.subheader("📋 Dataset Preview")

st.dataframe(df, use_container_width=True)