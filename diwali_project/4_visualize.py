# ============================================================
# FILE 4: VISUALIZATIONS (3 Charts)
# diwali_project/4_visualize.py
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

# Load clean data
data = pd.read_csv('diwali_clean.csv')

# Make figure with 3 side-by-side charts
fig, axes = plt.subplots(1, 3, figsize=(16, 5))
fig.suptitle('🪔 Diwali Sale Analysis', fontsize=16, fontweight='bold', y=1.02)

# ── CHART 1: Average Purchase by Gender ──────────────────
gender_avg = data.groupby('Gender')['Purchase'].mean()
bars1 = axes[0].bar(
    ['Female (0)', 'Male (1)'],
    gender_avg.values,
    color=['#1D9E75', '#EF9F27'],
    edgecolor='white',
    width=0.5
)
axes[0].set_title('Avg Purchase by Gender', fontweight='bold', pad=10)
axes[0].set_ylabel('Avg Purchase (₹)')
axes[0].set_ylim(0, 18000)
# Add value labels on top of bars
for bar in bars1:
    h = bar.get_height()
    axes[0].text(bar.get_x() + bar.get_width()/2, h + 200,
                 f'₹{h:,.0f}', ha='center', fontsize=10, fontweight='bold')

# ── CHART 2: Average Purchase by City Category ────────────
city_avg = data.groupby('City_Category')['Purchase'].mean()
bars2 = axes[1].bar(
    ['A (Metro)', 'B (Tier 2)', 'C (Town)'],
    city_avg.values,
    color=['#185FA5', '#D85A30', '#3B6D11'],
    edgecolor='white',
    width=0.5
)
axes[1].set_title('Avg Purchase by City', fontweight='bold', pad=10)
axes[1].set_ylabel('Avg Purchase (₹)')
axes[1].set_ylim(0, 18000)
for bar in bars2:
    h = bar.get_height()
    axes[1].text(bar.get_x() + bar.get_width()/2, h + 200,
                 f'₹{h:,.0f}', ha='center', fontsize=10, fontweight='bold')

# ── CHART 3: Top 5 Product Categories by Avg Purchase ────
top5 = data.groupby('Product_Category')['Purchase'].mean().nlargest(5)
bars3 = axes[2].bar(
    [f'Cat {i}' for i in top5.index],
    top5.values,
    color='#EF9F27',
    edgecolor='white',
    width=0.5
)
axes[2].set_title('Top 5 Product Categories', fontweight='bold', pad=10)
axes[2].set_ylabel('Avg Purchase (₹)')
axes[2].set_ylim(0, 25000)
for bar in bars3:
    h = bar.get_height()
    axes[2].text(bar.get_x() + bar.get_width()/2, h + 300,
                 f'₹{h:,.0f}', ha='center', fontsize=9, fontweight='bold')

plt.tight_layout()
plt.savefig('diwali_charts.png', dpi=150, bbox_inches='tight')
plt.show()
print("✅ Charts saved to diwali_charts.png")
