# Day 38: Stacking Classifier

import numpy as np

from sklearn.ensemble import StackingClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, ExtraTreesClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

# Dataset: Study Hours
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

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Base models
base_models = [
    ("decision_tree", DecisionTreeClassifier(random_state=42)),
    ("random_forest", RandomForestClassifier(n_estimators=100, random_state=42)),
    ("extra_trees", ExtraTreesClassifier(n_estimators=100, random_state=42))
]

# Final model
final_model = LogisticRegression()

# Create Stacking Classifier
model = StackingClassifier(
    estimators=base_models,
    final_estimator=final_model,
    cv=3
)

# Train model
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Evaluate
accuracy = accuracy_score(y_test, y_pred)

print("Stacking Classifier")
print("-------------------")
print("Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(y_test, y_pred, zero_division=0))

# Predict new student result
hours = float(input("\nEnter study hours: "))
prediction = model.predict([[hours]])

if prediction[0] == 1:
    print("Prediction: PASS")
else:
    print("Prediction: FAIL")


