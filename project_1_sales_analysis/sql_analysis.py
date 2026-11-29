import pandas as pd
import sqlite3

print("🚀 STARTING SCRIPT...")

# Connect to database
conn = sqlite3.connect('sales.db')

# --- QUERY 1: MONTHLY REVENUE ---
print("\nRunning Query 1...")
query_1 = """
SELECT 
    strftime('%Y-%m', date) as month,
    ROUND(SUM(total_amount), 2) as total_revenue,
    COUNT(transaction_id) as total_transactions
FROM sales
GROUP BY month
ORDER BY month
"""
result_df = pd.read_sql_query(query_1, conn)
print("📊 MONTHLY REVENUE TRENDS:")
print(result_df.to_string(index=False))


# --- QUERY 2: TOP 5 PRODUCTS ---
print("\nRunning Query 2...")
query_2 = """
SELECT 
    product,
    SUM(quantity) as units_sold,
    ROUND(SUM(total_amount), 2) as total_revenue
FROM sales
GROUP BY product
ORDER BY total_revenue DESC
LIMIT 5
"""
top_products_df = pd.read_sql_query(query_2, conn)
print("🏆 TOP 5 PRODUCTS BY REVENUE:")
print(top_products_df.to_string(index=False))


# --- QUERY 3: CUSTOMER PURCHASE PATTERNS ---
print("\nRunning Query 3...")
query_3 = """
SELECT 
    customer_id,
    COUNT(transaction_id) as total_orders,
    ROUND(SUM(total_amount), 2) as total_spent,
    ROUND(AVG(total_amount), 2) as avg_order_value
FROM sales
GROUP BY customer_id
HAVING COUNT(transaction_id) > 1
ORDER BY total_spent DESC
LIMIT 5
"""
top_customers_df = pd.read_sql_query(query_3, conn)
print("💎 TOP 5 MOST VALUABLE CUSTOMERS:")
print(top_customers_df.to_string(index=False))

print("\n✅ SCRIPT FINISHED SUCCESSFULLY!")
conn.close()