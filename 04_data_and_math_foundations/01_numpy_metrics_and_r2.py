"""Step 4.1: NumPy Foundations — Regression Error Metrics & R-Squared (R^2).

Formulas implemented from scratch with NumPy:
- Error (residuals):          e = y - y_pred
- Sum of Squared Errors:      SSE = sum((y - y_pred)^2)
- Mean Squared Error:         MSE = mean((y - y_pred)^2)
- Root Mean Squared Error:    RMSE = sqrt(MSE)
- Total Sum of Squares:       SST = sum((y - mean(y))^2)
- Coefficient of Determination: R^2 = 1 - (SSE / SST)
"""

import numpy as np

# Ground truth target values and model predictions
y_true = np.array([23, 78, 90, 89], dtype=float)
y_pred = np.array([21, 75, 67, 89], dtype=float)

# 1. Residuals (errors)
errors = y_true - y_pred

# 2. Squared error metrics
sse = np.sum(errors ** 2)
mse = np.mean(errors ** 2)
rmse = np.sqrt(mse)

# 3. Baseline variance (SST) and R^2 score
y_mean = np.mean(y_true)
sst = np.sum((y_true - y_mean) ** 2)
r_squared = 1.0 - (sse / sst)

print("Actual values (y):     ", y_true)
print("Predicted values:      ", y_pred)
print("Residuals (y - y_pred):", errors)
print(f"Mean of y:              {y_mean:.4f}")
print(f"SSE:                    {sse:.4f}")
print(f"MSE:                    {mse:.4f}")
print(f"RMSE:                   {rmse:.4f}")
print(f"SST:                    {sst:.4f}")
print(f"R^2 (Explained Ratio):  {r_squared:.4f}")
