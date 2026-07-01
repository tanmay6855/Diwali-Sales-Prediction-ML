# ============================================================
# FILE 5: PREDICT NEW CUSTOMER
# diwali_project/5_predict.py
# ============================================================

import pandas as pd
import pickle

# Load the saved model
with open('model.pkl', 'rb') as f:
    model = pickle.load(f)

print("✅ Model loaded!\n")

# ---------- Predict for ONE new customer ----------
# Gender        : 1 = Male, 0 = Female
# Age           : any number 18–65
# City_Category : 0 = A (Metro), 1 = B (Tier 2), 2 = C (Small Town)
# Product_Category: 1 to 20

new_customer = pd.DataFrame({
    'Gender':           [1],   # Male
    'Age':              [30],
    'City_Category':    [0],   # City A (Metro)
    'Product_Category': [5]
})

pred = model.predict(new_customer)[0]

print("👤 Customer Details:")
print("   Gender          : Male")
print("   Age             : 30")
print("   City            : A (Metro)")
print("   Product Category: 5")
print()
print(f"🛍️  Predicted Purchase Amount: ₹{pred:,.0f}")
print()

# Simple explanation
if pred > 16000:
    msg = "High spender 💰 — Target with premium Diwali offers!"
elif pred > 11000:
    msg = "Average spender 🛒 — Standard discounts should work well."
else:
    msg = "Budget shopper 🏷️ — Focus on value deals and combos."

print(f"📝 Insight: {msg}")

# ---------- Try multiple customers ----------
print("\n" + "="*50)
print("BATCH PREDICTIONS (5 customers)")
print("="*50)

customers = pd.DataFrame({
    'Gender':           [1, 0, 1, 0, 1],
    'Age':              [25, 40, 55, 28, 33],
    'City_Category':    [0, 1, 2, 0, 1],
    'Product_Category': [3, 8, 15, 1, 12]
})

predictions = model.predict(customers)

for i, p in enumerate(predictions):
    print(f"Customer {i+1}: ₹{p:,.0f}")
