#Write program for implementing Linear Regression. 
import numpy as np 
import matplotlib.pyplot as plt 
# House sizes in square feet 
X = np.array([800, 1000, 1200, 1500, 1800]) 
# Prices in thousands of dollars 
y = np.array([150, 180, 210, 260, 300]) 
# Calculate means 
mean_x = np.mean(X) 
mean_y = np.mean(y) 
n = len(X) 
# Calculate coefficients 
SS_xy = np.sum(y * X) - n * mean_y * mean_x 
SS_xx = np.sum(X * X) - n * mean_x * mean_x 
beta_1 = SS_xy / SS_xx 
beta_0 = mean_y - beta_1 * mean_x 
print(f"Intercept (β0): {beta_0:.2f}") 
print(f"Slope (β1): {beta_1:.4f}") 
# Prediction function 
def predict(x): 
    return beta_0 + beta_1 * x 
# Predicted prices for the dataset 
y_pred = predict(X) 
# Plotting 
plt.scatter(X, y, color='blue', label='Actual prices') 
plt.plot(X, y_pred, color='red', label='Regression line') 
plt.xlabel('House Size (sq ft)') 
plt.ylabel('Price (in $1000s)') 
plt.title('House Price Prediction by Size') 
plt.legend() 
plt.grid(True) 
plt.show() 
# Predict price for a new house size 
new_size = 1300 
predicted_price = predict(new_size) 
print(f"Predicted price for house size {new_size} sq ft: ${predicted_price*1000:.2f}") 