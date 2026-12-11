# Day 18: Train-Test Split

from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

# Dataset: Study hours
X = [[1], [2], [3], [4], [5],
     [6], [7], [8], [9], [10]]

# 0 = Fail, 1 = Pass
y = [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]