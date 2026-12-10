# Day 17: Classification

from sklearn.neighbors import KNeighborsClassifier

# Training data
X = [[1], [2], [3], [4], [5], [6], [7], [8]]

# 0 = Fail, 1 = Pass
y = [0, 0, 0, 0, 1, 1, 1, 1]

# Create model
model = KNeighborsClassifier(n_neighbors=3)

# Train model
model.fit(X, y)

# Predict for a new student
new_student = [[6]]

prediction = model.predict(new_student)

# Display result
print("Study Hours:", new_student[0][0])

if prediction[0] == 1:
    print("Prediction: PASS")
else:
    print("Prediction: FAIL")
