from model import LinearRegression
import numpy as np

# Sample data
X = np.array([[1], [2], [3], [4], [5]])
y = np.array([6, 10, 14, 18 , 22])

#actual equation is y = 4x + 2

# Create and train the model
model = LinearRegression(learning_rate=0.01, epochs=2000)
model.fit(X, y)

# Make predictions
predictions = model.predict([[6],[7],[8]]) # Expected: [26, 30, 34]
print("Predictions:", predictions)

#weights and bias
print("Weights:", model.get_weights())  
print("Bias:",model.get_bias())
