# generate_houses.py
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

np.random.seed(42)
random.seed(42)

print("⏳ Generating house dataset...")

houses = []
for i in range(5000):
    # Create realistic correlations
    sqft = np.random.normal(1800, 600)
    sqft = max(800, min(5000, sqft)) # Keep between 800 and 5000 sqft
    
    bedrooms = max(1, min(6, int(np.random.normal(3, 1))))
    bathrooms = max(1, min(4, int(np.random.normal(2, 0.5))))
    
    # Price = base + sqft * price_per_sqft + bedrooms * bonus + noise
    base_price = 200000
    price_per_sqft = np.random.uniform(80, 250)
    price = base_price + (sqft * price_per_sqft) + (bedrooms * 5000) + (bathrooms * 8000)
    price += np.random.normal(0, 30000) # Add random noise
    price = max(100000, min(1500000, price))
    
    houses.append({
        'house_id': f'HOUSE{str(i+1).zfill(5)}',
        'sqft': int(sqft),
        'bedrooms': bedrooms,
        'bathrooms': bathrooms,
        'price': int(price),
        'year_built': random.randint(1950, 2024),
        'lot_size': round(np.random.uniform(0.1, 2.0), 2),
        'garage_spaces': random.randint(0, 3),
        'neighborhood': random.choice(['Downtown', 'Suburbs', 'Rural', 'Beachfront']),
        'condition': random.choice(['Excellent', 'Good', 'Fair', 'Poor']),
    })

df = pd.DataFrame(houses)
df.to_csv('house_data.csv', index=False)
print("✅ Success! 'house_data.csv' has been created.")
print(f"📊 Dataset shape: {df.shape[0]} rows and {df.shape[1]} columns.")