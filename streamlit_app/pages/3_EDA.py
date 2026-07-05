import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.title("📈 Exploratory Data Analysis")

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
st.subheader("📋 Dataset Overview")

c1, c2, c3 = st.columns(3)

c1.metric("Rows", df.shape[0])
c2.metric("Columns", df.shape[1])
c3.metric("Missing Values", df.isnull().sum().sum())
st.subheader("📊 Business Summary")

col1, col2, col3, col4 = st.columns(4)

col1.metric("💰 Sales", f"${df['Sales'].sum():,.0f}")
col2.metric("📈 Profit", f"${df['Profit'].sum():,.0f}")
col3.metric("🏷 Avg Discount", round(df["Discount"].mean(),2))
col4.metric("📦 Avg Quantity", round(df["Quantity"].mean(),2))
sales_cat = (
    df.groupby("Category")["Sales"]
      .sum()
      .reset_index()
)

fig = px.bar(
    sales_cat,
    x="Category",
    y="Sales",
    color="Category",
    title="Sales by Category"
)

st.plotly_chart(fig, use_container_width=True)
profit_cat = (
    df.groupby("Category")["Profit"]
      .sum()
      .reset_index()
)

fig = px.bar(
    profit_cat,
    x="Category",
    y="Profit",
    color="Category",
    title="Profit by Category"
)

st.plotly_chart(fig, use_container_width=True)
left, right = st.columns(2)
fig1 = px.pie(
    df,
    names="Region",
    values="Sales",
    hole=0.5,
    title="Sales by Region"
)

left.plotly_chart(fig1, use_container_width=True)
fig2 = px.pie(
    df,
    names="Segment",
    values="Sales",
    hole=0.5,
    title="Sales by Segment"
)

right.plotly_chart(fig2, use_container_width=True)
df["Order Date"] = pd.to_datetime(df["Order Date"])

monthly = (
    df.groupby(df["Order Date"].dt.to_period("M"))["Sales"]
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
top = (
    df.groupby("Customer Name")["Sales"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
      .reset_index()
)

fig = px.bar(
    top,
    x="Sales",
    y="Customer Name",
    orientation="h",
    title="Top 10 Customers"
)

st.plotly_chart(fig, use_container_width=True)
st.subheader("💡 Key Insights")

st.success("Technology generates the highest sales.")

st.info("West region contributes the highest revenue.")

st.warning("Furniture has the lowest profit margin.")

st.success("Consumer Segment contributes the largest share of sales.")