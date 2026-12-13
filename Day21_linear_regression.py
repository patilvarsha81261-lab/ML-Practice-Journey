# Day 21: Linear Regression

from sklearn.linear_model import LinearRegression

# 1. Training data
# Study hours
X = [[1], [2], [3], [4], [5], [6]]

# Marks
y = [20, 30, 40, 50, 60, 70]

# 2. Create Linear Regression model
model = LinearRegression()

# 3. Train the model
model.fit(X, y)

# 4. Predict marks for 7 study hours
new_student = [[7]]

prediction = model.predict(new_student)
