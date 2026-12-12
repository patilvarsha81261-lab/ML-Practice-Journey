# Day 19: Model Evaluation

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)

# Actual results
y_actual = [1, 1, 0, 0, 1, 0, 1, 0]

# Predicted results
y_predicted = [1, 1, 0, 1, 1, 0, 0, 0]

# Calculate evaluation metrics
accuracy = accuracy_score(y_actual, y_predicted)
precision = precision_score(y_actual, y_predicted)
recall = recall_score(y_actual, y_predicted)
f1 = f1_score(y_actual, y_predicted)

# Confusion Matrix
cm = confusion_matrix(y_actual, y_predicted)

# Display results
print("Accuracy:", accuracy)
print("Precision:", precision)
print("Recall:", recall)
print("F1 Score:", f1)

print("\nConfusion Matrix:")
print(cm)