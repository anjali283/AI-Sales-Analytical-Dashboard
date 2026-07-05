import streamlit as st

st.title("ℹ️ About the Project")

st.markdown("""
## AI-Powered Business Intelligence & Sales Analytics

This project demonstrates an end-to-end **Data Analytics** workflow using the Superstore Sales dataset.

It combines **Python, SQL, Power BI, Machine Learning, and Streamlit** into one interactive application for business analysis and decision-making.
""")

st.divider()

st.subheader("👩‍💻 Developer")

st.success("""
**Anjali Singh**

B.Tech (Data Science)

Data Analyst | Python | SQL | Power BI | Machine Learning
""")

st.divider()

# -----------------------------
# Project Features
# -----------------------------

st.subheader("🚀 Project Features")

col1, col2 = st.columns(2)

with col1:
    st.info("""
📊 Interactive Dashboard

📈 Exploratory Data Analysis

💾 SQL Business Analysis

🤖 Machine Learning
""")

with col2:
    st.info("""
🧠 AI Business Insights

📉 Power BI Dashboard

📋 Data Visualization

🌐 Streamlit Web App
""")

st.divider()

# -----------------------------
# Technology Stack
# -----------------------------

st.subheader("🛠 Technology Stack")

tech1, tech2, tech3 = st.columns(3)

with tech1:
    st.metric("Language", "Python")

with tech2:
    st.metric("Database", "SQL")

with tech3:
    st.metric("Visualization", "Power BI")

tech4, tech5, tech6 = st.columns(3)

with tech4:
    st.metric("Framework", "Streamlit")

with tech5:
    st.metric("Library", "Plotly")

with tech6:
    st.metric("ML", "Scikit-Learn")

st.divider()

# -----------------------------
# Project Workflow
# -----------------------------

st.subheader("📂 Project Workflow")

st.markdown("""
**1️⃣ Data Cleaning**

- Removed missing values
- Prepared dataset for analysis

**2️⃣ Exploratory Data Analysis**

- Sales trends
- Profit analysis
- Regional performance

**3️⃣ SQL Analysis**

- Business queries
- Customer analysis
- Category insights

**4️⃣ Power BI Dashboard**

- Interactive business dashboard
- KPIs and visualizations

**5️⃣ Machine Learning**

- Linear Regression model
- Sales prediction

**6️⃣ AI Business Insights**

- Automated business insights
- Key findings and recommendations
""")

st.divider()

# -----------------------------
# Dataset
# -----------------------------

st.subheader("📁 Dataset")

st.success("""
**Dataset Used:** Superstore Sales Dataset

Contains customer orders, products, sales, profit,
shipping, regions, and categories for business analysis.
""")

st.divider()

st.caption("© 2026 | AI-Powered Business Intelligence & Sales Analytics")