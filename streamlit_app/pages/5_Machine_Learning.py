import streamlit as st
import pandas as pd
import plotly.express as px
import pickle
from pathlib import Path

st.title("🤖 Machine Learning")

st.markdown("### Sales Prediction using Linear Regression")

col1, col2 = st.columns(2)

with col1:
    st.info("""
**Model Used**

• Linear Regression

• Train-Test Split: 80% / 20%

• Target Variable: Sales

• Feature Used: Postal Code
""")

with col2:
    st.success("""
**Model Status**

✔ Model Trained

✔ Model Tested

✔ Model Saved (.pkl)

✔ Ready for Prediction
""")

st.divider()

st.subheader("📊 Model Performance")

c1, c2, c3 = st.columns(3)

c1.metric("MAE", "285.60")
c2.metric("MSE", "590635.27")
c3.metric("R² Score", "0.0001")

st.divider()

BASE_DIR = Path(__file__).resolve().parents[2]   # AI-Sales-Data folder
MODEL_PATH = BASE_DIR / "models" / "sales_model.pkl"

with open(MODEL_PATH, "rb") as file:
    model = pickle.load(file)

st.success("Model Loaded Successfully")

st.divider()

st.subheader("🔮 Predict Sales")

postal = st.number_input(
    "Enter Postal Code",
    value=10001
)

prediction = model.predict([[postal]])

st.metric(
    "Predicted Sales",
    f"${prediction[0]:.2f}"
)

st.divider()

st.subheader("Prediction Examples")

sample = pd.DataFrame({
    "Postal Code":[10001,10005,10010,10020,10050]
})

sample["Predicted Sales"] = model.predict(sample)

st.dataframe(
    sample,
    use_container_width=True
)

fig = px.bar(
    sample,
    x="Postal Code",
    y="Predicted Sales",
    color="Predicted Sales",
    title="Predicted Sales by Postal Code"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()

st.subheader("Machine Learning Workflow")

st.markdown("""
1. Load cleaned dataset

2. Select feature (Postal Code)

3. Split data into Train and Test

4. Train Linear Regression model

5. Predict Sales

6. Evaluate model

7. Save model (.pkl)
""")