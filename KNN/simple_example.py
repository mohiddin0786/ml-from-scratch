import numpy as np
from model import KNNeighbors

# Sample data
X = np.array([[1, 2], [2, 3], [3, 1], [6, 5], [7, 7], [8, 6]])
y = np.array([0, 0, 0, 1, 1, 1])

# Create and train the KNN model
model = KNNeighbors(k=3)
model.fit(X, y) 

# Make predictions
x = np.array([[5, 5], [2, 2], [7, 5]])
predictions = model.predict(x)

# Expected output: Predictions: [1 0 1]
print("Predictions:", predictions)


