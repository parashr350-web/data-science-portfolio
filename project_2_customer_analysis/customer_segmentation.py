# customer_segmentation.py
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from datetime import datetime

print("🧠 Starting Customer Segmentation...")

# 1. Load the data
df = pd.read_csv('customer_data.csv')
df['last_active_date'] = pd.to_datetime(df['last_active_date'])

# 2. Calculate RFM
# Recency = Days since last active (assuming "today" is Dec 31, 2024)
reference_date = datetime(2024, 12, 31)
df['Recency'] = (reference_date - df['last_active_date']).dt.days

# Frequency and Monetary are already in our dataset
df['Frequency'] = df['total_purchases']
df['Monetary'] = df['total_spent']

# 3. Select RFM columns for clustering
rfm = df[['Recency', 'Frequency', 'Monetary']]

# 4. Scale the data (Machine Learning needs numbers on the same scale)
scaler = StandardScaler()
rfm_scaled = scaler.fit_transform(rfm)

# 5. Apply K-Means Clustering (Let's find 3 segments)
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df['Cluster'] = kmeans.fit_predict(rfm_scaled)

# 6. Assign meaningful names to clusters based on their averages
# We will calculate the mean of each cluster to name them
cluster_means = df.groupby('Cluster')[['Recency', 'Frequency', 'Monetary']].mean()

# Print the means so we can see what each cluster represents
print("\n📊 Cluster Averages:")
print(cluster_means)

# Let's map the cluster numbers to names based on their characteristics
# Note: The cluster numbers (0,1,2) are random each time you run K-Means. 
# We will dynamically name them based on the Monetary value (highest = VIP)
vip_cluster = cluster_means['Monetary'].idxmax()
at_risk_cluster = cluster_means['Recency'].idxmax() # Highest recency = longest since last bought

def name_cluster(cluster):
    if cluster == vip_cluster:
        return 'VIP'
    elif cluster == at_risk_cluster:
        return 'At Risk'
    else:
        return 'Loyal'

df['Segment'] = df['Cluster'].apply(name_cluster)

# 7. Save the segmented data to a new CSV
df.to_csv('segmented_customers.csv', index=False)
print("\n✅ Segmentation complete! Saved to 'segmented_customers.csv'")

# 8. Create a Chart to visualize the segments
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x='Frequency', y='Monetary', hue='Segment', palette='Set1', s=100)
plt.title('Customer Segments: Frequency vs Monetary', fontsize=16)
plt.xlabel('Frequency (Number of Purchases)')
plt.ylabel('Monetary (Total Spent $)')
plt.tight_layout()
plt.savefig('customer_segments_chart.png')
plt.show()

print("📈 Chart saved as 'customer_segments_chart.png'")