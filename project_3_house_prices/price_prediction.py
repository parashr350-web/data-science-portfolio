# price_prediction.py
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import joblib

print("🤖 Starting Machine Learning pipeline...")

# 1. Load the data
df = pd.read_csv('house_data.csv')

# 2. Select our features (X) and target (y)
# Based on our EDA, sqft is the strongest predictor.
# Let's include bedrooms and bathrooms to see if they help slightly.
X = df[['sqft', 'bedrooms', 'bathrooms']]
y = df['price']

# 3. Split into Training (80%) and Testing (20%) sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print(f"📊 Training set: {len(X_train)} houses")
print(f"📊 Testing set: {len(X_test)} houses")

# 4. Initialize and Train the Model
model = LinearRegression()
model.fit(X_train, y_train)
print("✅ Model trained successfully!")

# 5. Make Predictions on the Test data
y_pred = model.predict(X_test)

# 6. Evaluate the Model
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print("\n📈 MODEL EVALUATION:")
print(f"R-squared (Accuracy): {r2:.3f} (This means our model explains {r2*100:.1f}% of the price variation)")
print(f"RMSE (Average Error): ${rmse:,.2f}")

# 7. Visualize Actual vs Predicted Prices
plt.figure(figsize=(10, 6))
plt.scatter(y_test, y_pred, alpha=0.5, color='purple')
# Draw a red line representing a perfect prediction
plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--', lw=2)
plt.title('Actual Price vs Predicted Price', fontsize=16)
plt.xlabel('Actual Price ($)')
plt.ylabel('Predicted Price ($)')
plt.tight_layout()
plt.savefig('actual_vs_predicted.png')
plt.show()

# 8. Save the model (Optional but professional)
joblib.dump(model, 'house_price_model.pkl')
print("💾 Model saved as 'house_price_model.pkl'")