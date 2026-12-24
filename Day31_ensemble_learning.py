# Day 31: Introduction to Ensemble Learning

from sklearn.ensemble import VotingClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression

# Training data
X = [[1], [2], [3], [4], [5],
     [6], [7], [8], [9], [10]]

# 0 = Fail, 1 = Pass
y = [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]

# Create individual models
model1 = DecisionTreeClassifier(random_state=42)
model2 = KNeighborsClassifier(n_neighbors=3)
model3 = LogisticRegression()

# Combine models
ensemble_model = VotingClassifier(
    estimators=[
        ('decision_tree', model1),
        ('knn', model2),
        ('logistic', model3)
    ],
    voting='hard'
)

# Train model
ensemble_model.fit(X, y)

# Predict
new_student = [[7]]
prediction = ensemble_model.predict(new_student)

print("Study Hours:", new_student[0][0])

if prediction[0] == 1:
    print("Student Result: PASS")
else:
    print("Student Result: FAIL")
