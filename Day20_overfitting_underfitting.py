# Day 20: Overfitting and Underfitting

from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# Training data
X_train = [[1], [2], [3], [4], [5], [6], [7], [8]]
y_train = [0, 0, 0, 0, 1, 1, 1, 1]

# Testing data
X_test = [[2], [4], [6], [8]]
y_test = [0, 0, 1, 1]

# 1. Underfitting model
underfit_model = DecisionTreeClassifier(max_depth=1)
underfit_model.fit(X_train, y_train)

# 2. Good fit model
good_model = DecisionTreeClassifier(max_depth=2, random_state=42)
good_model.fit(X_train, y_train)

# 3. Overfitting model
overfit_model = DecisionTreeClassifier(max_depth=None, random_state=42)
overfit_model.fit(X_train, y_train)

# Calculate accuracy
print("Underfitting Model")
print("Training Accuracy:",
      accuracy_score(y_train, underfit_model.predict(X_train)))
print("Testing Accuracy:",
      accuracy_score(y_test, underfit_model.predict(X_test)))

print("\nGood Fit Model")
print("Training Accuracy:",
      accuracy_score(y_train, good_model.predict(X_train)))
print("Testing Accuracy:",
      accuracy_score(y_test, good_model.predict(X_test)))

print("\nOverfitting Model")
print("Training Accuracy:",
      accuracy_score(y_train, overfit_model.predict(X_train)))
print("Testing Accuracy:",
      accuracy_score(y_test, overfit_model.predict(X_test)))