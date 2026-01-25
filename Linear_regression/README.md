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

## Usage
```python
from model import LinearRegression

model = LinearRegression(learning_rate=0.1, epochs=1000)
model.fit(X, y)
predictions = model.predict(X)
