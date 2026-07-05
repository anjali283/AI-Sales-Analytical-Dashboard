import streamlit as st

st.set_page_config(
    page_title="AI Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

st.markdown("""
<style>

.block-container{
    padding-top:2rem;
    padding-bottom:2rem;
    padding-left:3rem;
    padding-right:3rem;
}

div[data-testid="metric-container"]{
    background-color:#1E1E2E;
    border:1px solid #3A3A3A;
    padding:18px;
    border-radius:12px;
    box-shadow:0px 3px 10px rgba(0,0,0,0.3);
}

h1{
    color:#4F8BF9;
}

h2{
    color:#8AB4F8;
}

hr{
    border:1px solid #333;
}

</style>
""", unsafe_allow_html=True)

home = st.Page(
    "pages/1_Home.py",
    title="🏠 Home"
)

dashboard = st.Page(
    "pages/2_Dashboard.py",
    title="📊 Dashboard"
)

eda = st.Page(
    "pages/3_EDA.py",
    title="📈 EDA"
)

sql = st.Page(
    "pages/4_SQL_Analysis.py",
    title="🗄 SQL Analysis"
)

ml = st.Page(
    "pages/5_Machine_Learning.py",
    title="🤖 Machine Learning"
)

insights = st.Page(
    "pages/6_AI_Insights.py",
    title="💡 AI Insights"
)

about = st.Page(
    "pages/7_About.py",
    title="ℹ About"
)

pg = st.navigation([
    home,
    dashboard,
    eda,
    sql,
    ml,
    insights,
    about
])

pg.run()