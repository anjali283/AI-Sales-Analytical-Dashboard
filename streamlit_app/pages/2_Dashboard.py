import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.title("📊 Sales Dashboard")

current_dir = os.path.dirname(__file__)

csv_path = os.path.join(
    current_dir,
    "..",
    "..",
    "data",
    "cleaned",
    "cleaned_superstore.csv"
)

df = pd.read_csv(csv_path)

# Convert Order Date to datetime
df["Order Date"] = pd.to_datetime(df["Order Date"])

st.sidebar.header("🎛 Dashboard Filters")

region = st.sidebar.multiselect(
    "🌍 Select Region",
    options=sorted(df["Region"].unique()),
    default=sorted(df["Region"].unique())
)

category = st.sidebar.multiselect(
    "📦 Select Category",
    options=sorted(df["Category"].unique()),
    default=sorted(df["Category"].unique())
)

segment = st.sidebar.multiselect(
    "👥 Select Segment",
    options=sorted(df["Segment"].unique()),
    default=sorted(df["Segment"].unique())
)

st.sidebar.markdown("---")

customer_search = st.sidebar.text_input(
    "🔍 Search Customer"
)

filtered_df = df[
    (df["Region"].isin(region)) &
    (df["Category"].isin(category)) &
    (df["Segment"].isin(segment))
]

if customer_search:
    filtered_df = filtered_df[
        filtered_df["Customer Name"].str.contains(
            customer_search,
            case=False,
            na=False
        )
    ]

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order ID"].nunique()
total_customers = filtered_df["Customer Name"].nunique()

c1, c2, c3, c4 = st.columns(4)

c1.metric("💰 Total Sales", f"${total_sales:,.0f}")
c2.metric("📈 Total Profit", f"${total_profit:,.0f}")
c3.metric("📦 Orders", total_orders)
c4.metric("👥 Customers", total_customers)

st.divider()

sales_category = (
    filtered_df.groupby("Category")["Sales"]
    .sum()
    .reset_index()
)

fig = px.bar(
    sales_category,
    x="Category",
    y="Sales",
    color="Category",
    title="Sales by Category"
)

st.plotly_chart(fig, use_container_width=True)

profit_region = (
    filtered_df.groupby("Region")["Profit"]
    .sum()
    .reset_index()
)

fig = px.pie(
    profit_region,
    names="Region",
    values="Profit",
    title="Profit by Region"
)

st.plotly_chart(fig, use_container_width=True)

monthly = (
    filtered_df
    .groupby(filtered_df["Order Date"].dt.to_period("M"))["Sales"]
    .sum()
    .reset_index()
)

monthly["Order Date"] = monthly["Order Date"].astype(str)

fig = px.line(
    monthly,
    x="Order Date",
    y="Sales",
    markers=True,
    title="Monthly Sales Trend"
)

st.plotly_chart(fig, use_container_width=True)

top_customer = (
    filtered_df.groupby("Customer Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig = px.bar(
    top_customer,
    x="Sales",
    y="Customer Name",
    orientation="h",
    title="Top 10 Customers",
    color="Sales"
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("📋 Filtered Data")

st.dataframe(
    filtered_df,
    use_container_width=True
)

csv = filtered_df.to_csv(index=False)

st.download_button(
    "⬇ Download Filtered Data",
    csv,
    file_name="filtered_sales_data.csv",
    mime="text/csv"
)

st.subheader("💡 Business Insights")

st.success("Technology category contributes the highest sales.")

st.success("West region generates maximum revenue.")

st.success("Consumer segment dominates overall sales.")

st.success("Furniture category has lower profit margin.")