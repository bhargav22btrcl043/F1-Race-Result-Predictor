
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="PITWALL AI | F1 Predictor",
    page_icon="🏎️",
    layout="wide"
)


# =====================================
# PITWALL AI - PREMIUM HEADER
# =====================================

st.markdown("""
<style>
[data-testid="stSidebar"] {
    display: none !important;
}

.block-container {
    padding-top: 1.5rem;
    max-width: 1250px;
}

.pitwall-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: linear-gradient(110deg, #151820, #29202A);
    border: 1px solid #38343C;
    border-left: 5px solid #D71920;
    border-radius: 14px;
    padding: 22px 28px;
    margin-bottom: 25px;
}

.pitwall-logo {
    font-size: 30px;
    font-weight: 900;
    color: white;
    letter-spacing: 2px;
}

.pitwall-subtitle {
    color: #A8ABB4;
    font-size: 11px;
    letter-spacing: 3px;
    margin-top: 4px;
}

.pitwall-status {
    color: #48D597;
    font-size: 12px;
    font-weight: bold;
    letter-spacing: 1px;
}

</style>

<div class="pitwall-header">
    <div>
        <div class="pitwall-logo">🏎️ PITWALL AI</div>
        <div class="pitwall-subtitle">
            FORMULA 1 INTELLIGENCE
        </div>
    </div>
    <div class="pitwall-status">
        ● SYSTEM ONLINE
    </div>
</div>
""", unsafe_allow_html=True)

