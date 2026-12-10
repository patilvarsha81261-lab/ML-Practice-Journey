
# Day 17: Regression

from sklearn.linear_model import LinearRegression

# Training data
# Study hours
X = [[1], [2], [3], [4], [5], [6]]

# Student marks
y = [20, 30, 40, 50, 60, 70]

# Create model
model = LinearRegression()

# Train model
model.fit(X, y)

# Predict marks for 7 study hours
new_student = [[7]]

prediction = model.predict(new_student)

print("Study Hours:", new_student[0][0])
print("Predicted Marks:", prediction[0])
