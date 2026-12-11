
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

st.set_page_config(
    page_title="PITWALL AI",
    page_icon="🏎️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Hide Streamlit's default sidebar
st.markdown("""
<style>
[data-testid="stSidebar"] {
    display: none !important;
}
[data-testid="stSidebarCollapsedControl"] {
    display: none !important;
}
</style>
""", unsafe_allow_html=True)

# Horizontal navigation
nav1, nav2 = st.columns(2)

with nav1:
    st.page_link(
        "app.py",
        label="🏁 Historical Dashboard",
        use_container_width=True
    )

with nav2:
    st.page_link(
        "pages/1_Future_Race_Predictor.py",
        label="🚀 Future Race Predictor",
        use_container_width=True
    )

st.markdown("---")

