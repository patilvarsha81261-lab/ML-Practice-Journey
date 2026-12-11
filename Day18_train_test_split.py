# Day 18: Train-Test Split

from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

# Dataset: Study hours
X = [[1], [2], [3], [4], [5],
     [6], [7], [8], [9], [10]]

# 0 = Fail, 1 = Pass
y = [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]

# 1. Divide data into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 2. Create model
model = KNeighborsClassifier(n_neighbors=3)

# 3. Train model
model.fit(X_train, y_train)

# 4. Test model
accuracy = model.score(X_test, y_test)

print("Training data:", len(X_train))
print("Testing data:", len(X_test))
print("Model Accuracy:", accuracy)

# 5. Predict for a new student
prediction = model.predict([[7]])

if prediction[0] == 1:
    print("Prediction: Student may PASS")
else:
    print("Prediction: Student may FAIL")