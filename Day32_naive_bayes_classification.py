
# Day 32: Naive Bayes Classification

from sklearn.naive_bayes import GaussianNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Training data (Study Hours)
X = [[1], [2], [3], [4], [5],
     [6], [7], [8], [9], [10]]

# 0 = Fail, 1 = Pass
y = [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create Naive Bayes model
model = GaussianNB()

# Train the model
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)

print("Actual Results:", y_test)
print("Predicted Results:", y_pred)
print("Model Accuracy:", accuracy)

# Predict new student result
new_student = [[7]]

prediction = model.predict(new_student)

if prediction[0] == 1:
    print("Student will Pass")
else:
    print("Student will Fail")

