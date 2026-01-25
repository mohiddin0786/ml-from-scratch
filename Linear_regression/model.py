import numpy as np;

class LinearRegression:
    def __init__(self, learning_rate=0.01, epochs=1000):
        self.learning_rate = learning_rate
        self.epochs = epochs
        self.weights =  None
        self.bias = 0
    
    #fit method to train the model
    def fit(self, X:np.ndarray, y:np.ndarray):

        #Training the model using Gradient Descent
        n_samples, n_features = X.shape
        self.weights = np.zeros(n_features)
        self.bias = 0

        # Gradient Descent
        for _ in range(self.epochs):
            y_predicted = np.dot(X, self.weights) + self.bias
            dw = (1/n_samples) * np.dot(X.T, (y_predicted - y))
            db = (1/n_samples) * np.sum(y_predicted - y)
            self.weights -= self.learning_rate * dw
            self.bias -= self.learning_rate * db

    #predict method to make predictions
    def predict(self, X:np.ndarray) -> np.ndarray:
        y_predicted = np.dot(X, self.weights) + self.bias
        return y_predicted
    
    #get weights 
    def get_weights(self):
        return self.weights
    
    #get bias
    def get_bias(self):
        return self.bias03
