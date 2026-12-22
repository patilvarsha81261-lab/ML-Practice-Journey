# Day 29: Decision Tree Classification

from sklearn.tree import DecisionTreeClassifier

# Training data (Study Hours)
X = [[1], [2], [3], [4], [5],
     [6], [7], [8], [9], [10]]

# 0 = Fail, 1 = Pass
y = [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]

# Create Decision Tree model
model = DecisionTreeClassifier(random_state=42)

# Train model
model.fit(X, y)
