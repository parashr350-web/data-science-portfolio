# 📊 Sales Data Analysis (SQL & Python)

## 📌 Project Overview
This project analyzes 10,000 transaction records from a fictional e-commerce store for the year 2024. The goal is to identify revenue trends, top-performing products, and high-value customers to help the business make data-driven decisions.

## 🛠️ Technologies Used
- **Python** (Pandas, Matplotlib, Seaborn)
- **SQL** (SQLite via Python)
- **Data Generation** (NumPy, Random)

## 🔍 Key Business Questions Answered
1. **Revenue Trends:** The revenue trend is not linear over the year 2024.
2. **Top Products:** The most revenue generating products are "Laptop Pro","Monitor 27"","External SSD" in the year 2024.
3. **Customer Patterns:** The most valuable repeat customers are "CUST0237","CUST0031","CUST0309" for the year 2024.

## 📈 Key Insights
- **Seasonality:** Revenue peaked in March at $789573.04, and dropped during April.
- **Product Performance:** The "Laptop Pro" is the top revenue driver, generating over $4848962.70 alone, though accessories like monitors also perform well.
- **Customer Loyalty:** Our top 5 customers spend an average of $1521.00 per order, showing a strong segment of high-value buyers.

## 📂 Files in this Repository
- `generate_data.py`: Python script to generate the 10,000-row dataset.
- `sql_analysis.py`: Runs SQL queries to extract business metrics.
- `sales_charts.py`: Generates visualizations from the data.
- `sales_data.csv`: The raw dataset.
- `chart_monthly_revenue.png` & `chart_top_products.png`: Visual reports.

## 🚀 How to Run This Project
1. Clone the repository.
2. Set up a virtual environment and activate it.
3. Install dependencies: `pip install pandas numpy matplotlib seaborn`
4. Run the data generation: `python generate_data.py`
5. Run the SQL analysis: `python sql_analysis.py`
6. Generate charts: `python sales_charts.py`