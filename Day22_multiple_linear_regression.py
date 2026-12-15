# Day 22: Multiple Linear Regression

from sklearn.linear_model import LinearRegression

# 1. Training data
# [Study Hours, Attendance]
X = [
    [1, 60],
    [2, 65],
    [3, 70],
    [4, 75],
    [5, 80],
    [6, 85]
]

# Student marks
y = [40, 45, 50, 55, 60, 65]

# 2. Create model
model = LinearRegression()

# 3. Train model
model.fit(X, y)

# 4. Predict marks for a new student
new_student = [[7, 90]]

prediction = model.predict(new_student)