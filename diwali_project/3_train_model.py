# ============================================================
# FILE 3: TRAIN THE MODEL
# diwali_project/3_train_model.py
# ============================================================

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
import pickle

# Load the clean data
data = pd.read_csv('diwali_clean.csv')

# ---------- Split into X (features) and y (target) ----------
X = data[['Gender', 'Age', 'City_Category', 'Product_Category']]
y = data['Purchase']

print("Features (X):")
print(X.head(3))
print()
print("Target (y):")
print(y.head(3))
print()

# ---------- Train/Test Split: 80% train, 20% test ----------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print(f"Training samples : {len(X_train)}")
print(f"Testing  samples : {len(X_test)}")
print()

# ---------- Train Linear Regression ----------
model = LinearRegression()
model.fit(X_train, y_train)

print("✅ Model trained successfully!")
print()

# ---------- Evaluate the Model ----------
y_pred = model.predict(X_test)

r2  = r2_score(y_test, y_pred)
mae = mean_absolute_error(y_test, y_pred)

print("📈 MODEL PERFORMANCE:")
print(f"   R² Score (accuracy)     : {r2:.2f}  (1.0 = perfect)")
print(f"   MAE (avg error in ₹)    : ₹{mae:,.0f}")
print()

# Save the model to a file (so app.py can use it)
with open('model.pkl', 'wb') as f:
    pickle.dump(model, f)

print("✅ Model saved to model.pkl")
