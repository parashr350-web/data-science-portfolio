# sales_charts.py
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
import seaborn as sns

# Set a beautiful style for our charts
sns.set_theme(style="whitegrid")

print("📈 Connecting to database to generate charts...")
conn = sqlite3.connect('sales.db')

# --- CHART 1: MONTHLY REVENUE TREND ---
query_trend = """
SELECT strftime('%Y-%m', date) as month, SUM(total_amount) as revenue
FROM sales GROUP BY month ORDER BY month
"""
df_trend = pd.read_sql_query(query_trend, conn)

plt.figure(figsize=(12, 5))
plt.plot(df_trend['month'], df_trend['revenue'], marker='o', color='blue', linewidth=2)
plt.title('Monthly Revenue Trend (2024)', fontsize=16)
plt.xlabel('Month')
plt.ylabel('Total Revenue ($)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('chart_monthly_revenue.png') # This saves the image to your folder!
plt.show()

# --- CHART 2: TOP PRODUCTS ---
query_products = """
SELECT product, total_revenue FROM (
    SELECT product, SUM(total_amount) as total_revenue 
    FROM sales GROUP BY product
) ORDER BY total_revenue DESC LIMIT 5
"""
df_products = pd.read_sql_query(query_products, conn)

plt.figure(figsize=(10, 5))
sns.barplot(data=df_products, x='total_revenue', y='product', hue='product', palette='viridis', legend=False)
plt.title('Top 5 Products by Revenue', fontsize=16)
plt.xlabel('Total Revenue ($)')
plt.ylabel('Product')
plt.tight_layout()
plt.savefig('chart_top_products.png')
plt.show()

conn.close()
print("✅ Charts generated and saved as PNG files!")