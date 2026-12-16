
from sklearn.linear_model import Ridge, Lasso

# Training data
X = [[1], [2], [3], [4], [5], [6]]
y = [20, 30, 40, 50, 60, 70]

# Create Ridge model
ridge_model = Ridge(alpha=1.0)

# Train Ridge model
ridge_model.fit(X, y)

# Ridge prediction
ridge_prediction = ridge_model.predict([[7]])

# Create Lasso model
lasso_model = Lasso(alpha=1.0)

# Train Lasso model
lasso_model.fit(X, y)

# Lasso prediction
lasso_prediction = lasso_model.predict([[7]])

# Display results
print("Ridge Prediction:", ridge_prediction[0])
print("Lasso Prediction:", lasso_prediction[0])
