import streamlit as st

st.title("🏠 AI-Powered Sales Analytics Platform")

st.markdown("""
### Welcome 👋

This project demonstrates a complete **Data Analytics & Machine Learning workflow**
using the Superstore Sales dataset.
""")

st.divider()

st.subheader("📌 Project Overview")

st.info("""
This application combines Data Analysis, SQL, Power BI,
Machine Learning and AI-generated insights into one interactive dashboard.
""")

st.divider()

st.subheader("🛠 Technologies Used")

col1, col2 = st.columns(2)

with col1:
    st.success("""
🐍 Python

📊 Pandas

📈 Plotly

💾 SQL

🤖 Scikit-Learn
""")

with col2:
    st.success("""
📉 Power BI

🖥 Streamlit

📚 Jupyter Notebook

📦 Pickle

📋 CSV Dataset
""")

st.divider()


st.subheader("🚀 Project Workflow")

c1, c2, c3 = st.columns(3)

with c1:
    st.metric("Phase 1", "EDA")

with c2:
    st.metric("Phase 2", "SQL")

with c3:
    st.metric("Phase 3", "Power BI")

c4, c5, c6 = st.columns(3)

with c4:
    st.metric("Phase 4", "Machine Learning")

with c5:
    st.metric("Phase 5", "AI Insights")

with c6:
    st.metric("Dataset", "Superstore")

st.divider()

st.subheader("✨ Features")

st.markdown("""
✅ Interactive Sales Dashboard

✅ Exploratory Data Analysis

✅ SQL Business Queries

✅ Power BI Dashboard

✅ Machine Learning Model

✅ AI Business Insights
""")

st.divider()

st.success("👈 Use the left sidebar to explore each project phase.")