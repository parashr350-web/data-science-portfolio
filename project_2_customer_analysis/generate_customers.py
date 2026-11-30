# generate_customers.py
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Set seed for reproducibility
np.random.seed(42)
random.seed(42)

print("⏳ Generating customer dataset...")

data = []
for i in range(1000):
    # Generate a join date within the last year
    join_date = datetime(2024, 1, 1) + timedelta(days=random.randint(0, 365))
    
    # Generate last active date (some are recent, some are old)
    days_since_active = random.randint(1, 300)
    last_active = datetime(2024, 12, 31) - timedelta(days=days_since_active)
    
    # If they joined after their last active date, swap them
    if join_date > last_active:
        join_date, last_active = last_active, join_date

    # --- NEW CORRELATED DATA LOGIC ---
    purchases = random.randint(1, 50)
    # We make spending depend on purchases to create a realistic trend
    spent = (purchases * random.uniform(40, 100)) + random.uniform(10, 100)
    
    data.append({
        'customer_id': f'CUST{str(i+1).zfill(4)}',
        'join_date': join_date,
        'last_active_date': last_active,
        'total_purchases': purchases,
        'total_spent': round(spent, 2),
        'preferred_device': random.choice(['Mobile', 'Desktop', 'Tablet']),
        'newsletter_subscribed': random.choice([True, False])
    })

# Create DataFrame
df = pd.DataFrame(data)

# Save to CSV
df.to_csv('customer_data.csv', index=False)
print("✅ Success! 'customer_data.csv' has been created.")
print(f"📊 Dataset shape: {df.shape[0]} rows and {df.shape[1]} columns.")