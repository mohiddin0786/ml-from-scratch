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

## Usage
```python
model = LogisticRegression(learning_rate=0.1, epochs=1000)
model.fit(X, y)
model.predict(X)
