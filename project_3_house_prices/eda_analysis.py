# eda_analysis.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("🔍 Loading data for EDA...")
df = pd.read_csv('house_data.csv')

# Set the style for our charts
sns.set_theme(style="whitegrid")

# 1. Create a Correlation Heatmap (Numeric columns only)
plt.figure(figsize=(10, 8))
# Select only numeric columns for correlation
numeric_df = df.select_dtypes(include=['float64', 'int64'])
correlation_matrix = numeric_df.corr()

# Create the heatmap
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".2f", linewidths=0.5)
plt.title('Feature Correlation Matrix', fontsize=16)
plt.tight_layout()
plt.savefig('correlation_heatmap.png')
plt.show()

# 2. Price vs Square Footage (Scatter Plot)
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x='sqft', y='price', alpha=0.5, color='blue')
plt.title('House Price vs Square Footage', fontsize=16)
plt.xlabel('Square Footage')
plt.ylabel('Price ($)')
plt.tight_layout()
plt.savefig('price_vs_sqft.png')
plt.show()

# 3. Average Price by Neighborhood (Bar Chart)
plt.figure(figsize=(10, 6))
sns.barplot(data=df, x='neighborhood', y='price', palette='viridis')
plt.title('Average House Price by Neighborhood', fontsize=16)
plt.xlabel('Neighborhood')
plt.ylabel('Average Price ($)')
plt.tight_layout()
plt.savefig('price_by_neighborhood.png')
plt.show()

print("✅ EDA Complete! Check your folder for the 3 new chart images.")