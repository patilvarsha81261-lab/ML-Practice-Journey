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

# 5. Display result
print("Study Hours:", new_student[0][0])
print("Predicted Marks:", prediction[0])

# 6. Display slope and intercept
print("Slope:", model.coef_[0])
print("Intercept:", model.intercept_)