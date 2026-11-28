"""Step 5.2.3: Lasso Regression (L1 Regularization) with Scikit-Learn.

Demonstrates fitting `sklearn.linear_model.Lasso` on a simple 2D dataset,
inspecting the learned coefficients & intercept, and making a prediction.
"""

from sklearn import linear_model

# Training data: y = 0.5 * x1 + 0.5 * x2 (symmetric features)
X = [[0, 0], [1, 1]]
y = [0, 1]

# Create and train a Lasso model with L1 penalty alpha=0.1
reg = linear_model.Lasso(alpha=0.1)
reg.fit(X, y)

# Predict on a new point and inspect learned weights
prediction = reg.predict([[1, 1]])
print("Coefficients:", reg.coef_)
print("Intercept:   ", reg.intercept_)
print("Prediction for [1, 1]:", prediction)
