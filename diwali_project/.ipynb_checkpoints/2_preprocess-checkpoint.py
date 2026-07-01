# ============================================================
# FILE 2: DATA PREPROCESSING
# diwali_project/2_preprocess.py
# ============================================================

import pandas as pd
from sklearn.preprocessing import LabelEncoder

# Load the dataset we created in File 1
data = pd.read_csv('diwali_data.csv')

print("📊 BEFORE Preprocessing:")
print(data.head(5))
print()

# ---------- Label Encoding ----------
# Computers understand numbers, not words like "M" or "A"
# LabelEncoder converts: M→1, F→0 | A→0, B→1, C→2

le = LabelEncoder()

data['Gender']        = le.fit_transform(data['Gender'])
data['City_Category'] = le.fit_transform(data['City_Category'])

print("✅ AFTER Preprocessing (text → numbers):")
print(data.head(5))
print()

# Check for missing values
print("Missing values in each column:")
print(data.isnull().sum())

# Save the cleaned data
data.to_csv('diwali_clean.csv', index=False)
print()
print("✅ Clean data saved to diwali_clean.csv")
