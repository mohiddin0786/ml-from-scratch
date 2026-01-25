import numpy as np
from model import LogisticRegression

X = np.array([[1], [2], [3], [4]])
y = np.array([0, 0, 1, 1])

# Create and train the Logistic Regression model
model = LogisticRegression(learning_rate=0.1, epochs=1000)
model.fit(X, y)

# Make predictions
predictions = model.predict(X)

# probabilities of each class(0 and 1)
print("Probabilities:", model.predict_proba(X))

# Print predictions
print("Predictions:", predictions)