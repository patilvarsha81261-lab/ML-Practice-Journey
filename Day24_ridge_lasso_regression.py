
from sklearn.linear_model import Ridge, Lasso

# Training data
X = [[1], [2], [3], [4], [5], [6]]
y = [20, 30, 40, 50, 60, 70]

# Create Ridge model
ridge_model = Ridge(alpha=1.0)

# Train Ridge model
ridge_model.fit(X, y)