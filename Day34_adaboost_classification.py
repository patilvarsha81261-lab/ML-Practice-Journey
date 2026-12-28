
# Day 34: AdaBoost Classification

import numpy as np
from sklearn.ensemble import AdaBoostClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

# Dataset
# 0 = Fail, 1 = Pass
X = np.array([
    [1], [2], [3], [4], [5],
    [6], [7], [8], [9], [10],
    [2.5], [3.5], [4.5], [5.5], [6.5],
    [7.5], [8.5], [9.5], [1.5], [5.2]
])

y = np.array([
    0, 0, 0, 0, 1,
    1, 1, 1, 1, 1,
    0, 0, 1, 1, 1,
    1, 1, 1, 0, 1
])

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create AdaBoost model
model = AdaBoostClassifier(
    n_estimators=50,
    learning_rate=1.0,
    random_state=42
)

# Train model
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Evaluate model
accuracy = accuracy_score(y_test, y_pred)

print("AdaBoost Classification")
print("-----------------------")
print("Accuracy:", accuracy * 100, "%")
print("\nClassification Report:")
print(classification_report(y_test, y_pred, zero_division=0))

# Predict new student
hours = float(input("\nEnter study hours: "))
prediction = model.predict([[hours]])

if prediction[0] == 1:
    print("Prediction: PASS")
else:
    print("Prediction: FAIL")
