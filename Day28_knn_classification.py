# Day 28: K-Nearest Neighbors (KNN)

from sklearn.neighbors import KNeighborsClassifier

# Training data (Study Hours)
X = [[1], [2], [3], [4], [5],
     [6], [7], [8], [9], [10]]

# 0 = Fail, 1 = Pass
y = [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]

# Create KNN model
model = KNeighborsClassifier(n_neighbors=3)

# Train model
model.fit(X, y)

# Predict for a new student
new_student = [[7]]

prediction = model.predict(new_student)


# Display result
print("Study Hours:", new_student[0][0])

if prediction[0] == 1:
    print("Student Result: PASS")
else:
    print("Student Result: FAIL")

