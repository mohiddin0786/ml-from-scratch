# ml-from-scratch

Started my ML journey with fundamental models from scratch.

Created modules that carries maths behind models like linear reggression , logistic regression , KNN_ algorithm

# Linear Regression from Scratch

This module implements Linear Regression using Gradient Descent
without relying on machine learning libraries such as scikit-learn.

## Objective
To understand the internal working of linear regression by
implementing it from first principles using NumPy.

## Model
The model learns parameters `w` (weights) and `b` (bias) such that:
y = Xw + b

## Loss Function
Mean Squared Error (MSE):
MSE = (1/n) * Σ(y_pred - y)²

## Optimization
Gradient Descent is used to minimize the loss function by
iteratively updating the parameters.

## Time Complexity
- Training: O(n × d × epochs)
- Prediction: O(n × d)

where:
- n = number of samples
- d = number of features

# Logistic Regression from Scratch

This module implements Logistic Regression using NumPy without relying
on machine learning libraries.

## Objective
To understand binary classification by implementing logistic regression
from first principles.

## Model
z = Xw + b  
p = sigmoid(z)

The sigmoid function maps real values into probabilities between 0 and 1.

## Loss Function
Binary Cross-Entropy Loss

## Optimization
Gradient Descent is used to minimize the loss by updating parameters
iteratively.

## Time Complexity
- Training: O(n × d × epochs)
- Prediction: O(n × d)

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
