from sklearn.neighbors import KNeighborsClassifier

# Training data (Study Hours)
X = [[1], [2], [3], [4], [5], [6], [7], [8]]

# Labels: 0 = Fail, 1 = Pass
y = [0, 0, 0, 0, 1, 1, 1, 1]

# Create model
model = KNeighborsClassifier(n_neighbors=3)

# Train model
model.fit(X, y)
