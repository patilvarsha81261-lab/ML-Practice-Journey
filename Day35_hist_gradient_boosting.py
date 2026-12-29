# Day 35: HistGradientBoosting Classification

import numpy as np

from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

# Dataset
# 0 = Fail, 1 = Pass
X = np.array([
    [1], [2], [3], [4], [5],
    [6], [7], [8], [9], [10],
    [2.5], [3.5], [4.5], [5.5], [6.5],
    [7.5], [8.5], [9.5], [1.5], [5.2],
    [3.2], [4.2], [6.2], [7.2], [8.2],
    [2.2], [5.8], [9.2], [1.8], [6.8]
])

y = np.array([
    0, 0, 0, 0, 1,
    1, 1, 1, 1, 1,
    0, 0, 1, 1, 1,
    1, 1, 1, 0, 1,
    0, 1, 1, 1, 1,
    0, 1, 1, 0, 1
])


# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Create model
model = HistGradientBoostingClassifier(
    max_iter=100,
    learning_rate=0.1,
    random_state=42
)

# Train model
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Evaluation
accuracy = accuracy_score(y_test, y_pred)

print("HistGradientBoosting Classification")
print("-----------------------------------")
print("Accuracy:", round(accuracy * 100, 2), "%")
print("\nClassification Report:")
print(classification_report(y_test, y_pred, zero_division=0))

# New student prediction
hours = float(input("\nEnter study hours: "))
prediction = model.predict([[hours]])

if prediction[0] == 1:
    print("Prediction: PASS")
else:
    print("Prediction: FAIL")

