# 👥 Customer Behavior & Segmentation Analysis

## 📌 Project Overview
This project uses **RFM (Recency, Frequency, Monetary) Analysis** and **K-Means Clustering** (Machine Learning) to segment 1,000 customers into distinct groups. This helps businesses identify their most valuable customers (VIPs) and those at risk of churning.

## 🛠️ Technologies Used
- **Python** (Pandas, NumPy)
- **Machine Learning** (Scikit-learn: StandardScaler, KMeans)
- **Data Visualization** (Matplotlib, Seaborn)

## 🔍 How it Works
1. **Data Generation:** Created a synthetic dataset of 1,000 customers.
2. **RFM Calculation:** Calculated how recently they bought, how often they buy, and how much they spend.
3. **Scaling:** Standardized the data so the ML algorithm treats all features equally.
4. **K-Means Clustering:** Grouped customers into 3 clusters based on their behavior.
5. **Segment Naming:** Dynamically assigned names (VIP, Loyal, At Risk) based on cluster averages.

## 📈 Key Insights
- **VIPs:** Our highest spenders (avg $2,700) who buy frequently and recently.
- **Loyalists:** Steady customers with moderate spend and frequency.
- **At Risk:** Customers who used to spend well but haven't purchased in over 200 days. (Recommendation: Send a win-back email campaign).

## 📂 Files in this Repository
- `generate_customers.py`: Script to create the 1,000-customer dataset.
- `customer_segmentation.py`: ML script using K-Means for segmentation.
- `customer_data.csv`: The raw dataset.
- `segmented_customers.csv`: The dataset with the new "Segment" column.
- `customer_segments_chart.png`: The scatter plot visualization.

## 🚀 How to Run
1. Activate your virtual environment.
2. Install dependencies: `pip install pandas scikit-learn matplotlib seaborn`
3. Run: `python generate_customers.py`
4. Run: `python customer_segmentation.py`