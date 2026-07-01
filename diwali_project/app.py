# ============================================================
# FILE 6: STREAMLIT WEB APP
# diwali_project/app.py
#
# HOW TO RUN:
#   pip install streamlit
#   streamlit run app.py
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder

# ── Page config ──────────────────────────────────────────
st.set_page_config(
    page_title="Diwali Sale Predictor",
    page_icon="🪔",
    layout="centered"
)

# ── Train model once when app starts ─────────────────────
@st.cache_resource
def train_model():
    np.random.seed(42)
    n = 200
    data = pd.DataFrame({
        'Gender':           np.random.choice(['M', 'F'], n),
        'Age':              np.random.randint(18, 65, n),
        'City_Category':    np.random.choice(['A', 'B', 'C'], n),
        'Product_Category': np.random.randint(1, 20, n),
        'Purchase':         np.random.randint(5000, 23000, n)
    })
    le = LabelEncoder()
    data['Gender']        = le.fit_transform(data['Gender'])
    data['City_Category'] = le.fit_transform(data['City_Category'])
    X = data[['Gender', 'Age', 'City_Category', 'Product_Category']]
    y = data['Purchase']
    model = LinearRegression()
    model.fit(X, y)
    return model

model = train_model()

# ── App UI ────────────────────────────────────────────────
st.title("🪔 Diwali Sale Purchase Predictor")
st.write("Enter customer details below to predict their Diwali purchase amount.")
st.divider()

# Input widgets
gender  = st.selectbox("👤 Gender", ["Male", "Female"])
age     = st.slider("🎂 Age", min_value=18, max_value=65, value=30)
city    = st.selectbox("🏙️ City Category", ["A — Metro", "B — Tier 2 City", "C — Small Town"])
product = st.slider("🛒 Product Category (1–20)", min_value=1, max_value=20, value=5)

st.divider()

# Predict button
if st.button("🔮 Predict Purchase Amount", use_container_width=True):
    # Encode inputs
    g = 1 if gender == "Male" else 0
    c = 0 if "A" in city else (1 if "B" in city else 2)

    inp  = pd.DataFrame({'Gender':[g], 'Age':[age], 'City_Category':[c], 'Product_Category':[product]})
    pred = model.predict(inp)[0]

    # Show result
    st.success(f"### 💰 Predicted Purchase: ₹{pred:,.0f}")

    # Insight
    if pred > 16000:
        st.info("🏆 High spender! Target with premium Diwali bundles and early access deals.")
    elif pred > 11000:
        st.info("🛒 Average spender. Standard sale discounts and combo offers should work well.")
    else:
        st.info("🏷️ Budget shopper. Focus on entry-level products and value-for-money combos.")

    # Show input summary
    st.write("**Summary of inputs:**")
    summary = pd.DataFrame({
        'Feature': ['Gender', 'Age', 'City', 'Product Category'],
        'Value':   [gender, age, city.split('—')[0].strip(), product]
    })
    st.dataframe(summary, hide_index=True, use_container_width=True)
