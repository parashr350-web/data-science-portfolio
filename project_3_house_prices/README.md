# 🏠 House Price Prediction (Machine Learning)

## 📌 Project Overview
This project builds a predictive model to estimate house prices based on property features. It demonstrates a complete Machine Learning pipeline: Exploratory Data Analysis (EDA), Model Training, and Evaluation.

## 🛠️ Technologies Used
- **Python** (Pandas, NumPy)
- **Machine Learning** (Scikit-learn: Linear Regression)
- **Data Visualization** (Matplotlib, Seaborn)

## 🔍 The Workflow
1. **EDA:** Generated a heatmap to find correlations. Found that Square Footage (`sqft`) has the highest correlation (0.71) with price.
2. **Modeling:** Split 5,000 houses into an 80% training set and a 20% testing set.
3. **Prediction:** Trained a Linear Regression model using `sqft`, `bedrooms`, and `bathrooms`.
4. **Evaluation:** Measured model performance using R-squared and RMSE.

## 📈 Results
- **R-squared:** 0.505 (The model explains ~50.5% of the variance in house prices).
- **RMSE:** $95,793 (Average prediction error).
- **Insight:** The model performs well on mid-range homes but underestimates luxury homes, indicating that more features (like location or year built) are needed for higher accuracy.

## 📂 Files in this Repository
- `generate_houses.py`: Generates the 5,000 synthetic house records.
- `eda_analysis.py`: Creates the correlation heatmap and price charts.
- `price_prediction.py`: Trains the ML model and outputs the results.
- `actual_vs_predicted.png`: The evaluation chart.