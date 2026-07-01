# ============================================================
# FILE 1: CREATE DATASET
# diwali_project/1_create_dataset.py
# ============================================================

import pandas as pd
import numpy as np

# Set seed so we get same data every time
np.random.seed(42)

n = 200  # number of rows

# Create the dataset with 5 columns
data = pd.DataFrame({
    'Gender':           np.random.choice(['M', 'F'], n),
    'Age':              np.random.randint(18, 65, n),
    'City_Category':    np.random.choice(['A', 'B', 'C'], n),
    'Product_Category': np.random.randint(1, 20, n),
    'Purchase':         np.random.randint(5000, 23000, n)
})

# Save to CSV so other files can use it
data.to_csv('diwali_data.csv', index=False)

print("✅ Dataset created!")
print(f"   Rows    : {len(data)}")
print(f"   Columns : {list(data.columns)}")
print()
print(data.head(10))
