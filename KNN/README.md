# K-Nearest Neighbors from Scratch

This module implements the K-Nearest Neighbors (KNN) classification
algorithm using NumPy.

## Objective
To understand distance-based classification without a training phase.

## Algorithm
1. Store training data
2. Compute distance between test point and all training points
3. Select k nearest neighbors
4. Predict class using majority voting

## Distance Metric
Euclidean Distance

## Time Complexity
- Prediction: O(n × d) per sample
- Memory: O(n × d)

## usage
```python
model = KNN(k=3)
model.fit(X_train, y_train)
predictions = model.predict(X_test)
