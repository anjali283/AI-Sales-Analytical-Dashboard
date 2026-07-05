import streamlit as st
import pandas as pd
import plotly.express as px
import os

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

st.title("🗄 SQL Analysis")
st.write("SQL Queries and Results")
st.subheader("Query 1: Total Sales by Category")

query1 = """
SELECT Category,
       SUM(Sales) AS Total_Sales
FROM Orders
GROUP BY Category;
"""

st.code(query1, language="sql")
result1 = (
    df.groupby("Category")["Sales"]
      .sum()
      .reset_index()
)

st.dataframe(result1)
st.subheader("Query 2: Total Profit by Region")

query2 = """
SELECT Region,
       SUM(Profit) AS Total_Profit
FROM Orders
GROUP BY Region;
"""

st.code(query2, language="sql")
result2 = (
    df.groupby("Region")["Profit"]
      .sum()
      .reset_index()
)

st.dataframe(result2)
st.subheader("Query 3: Top 10 Customers")

query3 = """
SELECT Customer_Name,
       SUM(Sales)
FROM Orders
GROUP BY Customer_Name
ORDER BY SUM(Sales) DESC
LIMIT 10;
"""

st.code(query3, language="sql")
result3 = (
    df.groupby("Customer Name")["Sales"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
      .reset_index()
)

st.dataframe(result3)
st.subheader("Query 4: Sales by Segment")

query4 = """
SELECT Segment,
       SUM(Sales)
FROM Orders
GROUP BY Segment;
"""

st.code(query4, language="sql")
result4 = (
    df.groupby("Segment")["Sales"]
      .sum()
      .reset_index()
)

st.dataframe(result4)
st.subheader("Query 5: Average Discount")

query5 = """
SELECT AVG(Discount)
FROM Orders;
"""

st.code(query5, language="sql")
st.metric("Average Discount", round(df["Discount"].mean(), 2))
st.subheader("Query 6: Top 10 Products")

query6 = """
SELECT Product_Name,
       SUM(Sales)
FROM Orders
GROUP BY Product_Name
ORDER BY SUM(Sales) DESC
LIMIT 10;
"""

st.code(query6, language="sql")
result6 = (
    df.groupby("Product Name")["Sales"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
      .reset_index()
)

st.dataframe(result6)

import plotly.express as px

fig = px.bar(
    result1,
    x="Category",
    y="Sales",
    color="Category",
    title="Total Sales by Category"
)

st.plotly_chart(fig, use_container_width=True)
