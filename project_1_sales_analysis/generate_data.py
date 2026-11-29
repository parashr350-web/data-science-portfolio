# generate_data.py
import pandas as pd
import numpy as np
import random

# Set seed so we get the exact same random numbers every time we run it
np.random.seed(42)
random.seed(42)

print("⏳ Generating 10,000 sales transactions...")

# 1. Generate dates for the year 2024
dates = pd.date_range(start='2024-01-01', end='2024-12-31', freq='D')

# 2. Define our products and their categories
products = ['Laptop Pro', 'Wireless Mouse', 'USB-C Hub', 'Monitor 27"', 
            'Keyboard Deluxe', 'Webcam HD', 'External SSD', 'Desk Lamp']

categories = {
    'Laptop Pro': 'Electronics', 
    'Wireless Mouse': 'Accessories',
    'USB-C Hub': 'Accessories', 
    'Monitor 27"': 'Electronics',
    'Keyboard Deluxe': 'Accessories', 
    'Webcam HD': 'Electronics',
    'External SSD': 'Storage', 
    'Desk Lamp': 'Office'
}

# 3. Generate 10,000 transactions
data = []
for i in range(10000):
    date = random.choice(dates)
    product = random.choice(products)
    quantity = random.randint(1, 5) # Customer buys 1 to 5 items
    
    # Set a base price for each product
    price_dict = {
        'Laptop Pro': 1299.99,
        'Wireless Mouse': 29.99,
        'USB-C Hub': 49.99,
        'Monitor 27"': 349.99,
        'Keyboard Deluxe': 79.99,
        'Webcam HD': 89.99,
        'External SSD': 159.99,
        'Desk Lamp': 39.99
    }
    price = price_dict[product]
    
    # Add the row to our data list
    data.append({
        'transaction_id': f'TXN{str(i+1).zfill(6)}', # TXN000001, TXN000002...
        'date': date,
        'product': product,
        'category': categories[product],
        'quantity': quantity,
        'price': price,
        'total_amount': round(quantity * price, 2),
        'customer_id': f'CUST{random.randint(1, 500):04d}', # 500 unique customers
        'region': random.choice(['North', 'South', 'East', 'West'])
    })

# 4. Convert the list to a Pandas DataFrame (like an Excel table)
df = pd.DataFrame(data)

# 5. Save it to a CSV file so we can use it in the next step
df.to_csv('sales_data.csv', index=False)

print("✅ Success! 'sales_data.csv' has been created.")
print(f"📊 Dataset shape: {df.shape[0]} rows and {df.shape[1]} columns.")