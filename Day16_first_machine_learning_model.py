# Day 16: First Machine Learning Model

# Import libraries
from sklearn.neighbors import KNeighborsClassifier

# 1. Training data
# Study hours
X = [
    [1],
    [2],
    [3],
    [4],
    [5],
    [6],
    [7],
    [8]
]

# Results: 0 = Fail, 1 = Pass
y = [0, 0, 0, 0, 1, 1, 1, 1]

# 2. Create ML model
model = KNeighborsClassifier(n_neighbors=3)

# 3. Train the model
model.fit(X, y)

# 4. Predict result for a new student
new_student = [[5]]

prediction = model.predict(new_student)

# 5. Display result
print("Study Hours:", new_student[0][0])

if prediction[0] == 1:
    print("Prediction: Student may PASS")
else:
    print("Prediction: Student may FAIL")
