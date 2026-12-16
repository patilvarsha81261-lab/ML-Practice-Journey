# Day 23: Polynomial Regression

from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression

# 1. Training data
X = [[1], [2], [3], [4], [5], [6]]
y = [2, 5, 10, 17, 26, 37]

# 2. Convert input into polynomial features
poly = PolynomialFeatures(degree=2)

X_poly = poly.fit_transform(X)

# 3. Create model
model = LinearRegression()

# 4. Train model
model.fit(X_poly, y)

# 5. Predict for a new input
new_value = [[7]]

new_value_poly = poly.transform(new_value)

prediction = model.predict(new_value_poly)

# 6. Display result
print("Input Value:", new_value[0][0])
print("Predicted Output:", prediction[0])