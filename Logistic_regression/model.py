import numpy as np 

class LogisticRegression:
    def __init__(self, learning_rate=0.01, epochs=1000 ):
        self.learning_rate = learning_rate
        self.epochs = epochs
        self.weights = None
        self.bias = 0

    #sigmoid function
    def _sigmoid(self, z):
        return 1 / (1 + np.exp(-z))
    
    #fit method to train the model
    def fit(self, X:np.ndarray, y:np.ndarray):
        n_samples, n_features = X.shape
        self.weights = np.zeros(n_features)
        self.bias = 0

        # Gradient Descent
        for _ in range(self.epochs):
            linear_model = np.dot(X, self.weights) + self.bias
            y_predicted = self._sigmoid(linear_model)

            dw = (1/n_samples) * np.dot(X.T, (y_predicted - y))
            db = (1/n_samples) * np.sum(y_predicted - y)

            self.weights -= self.learning_rate * dw
            self.bias -= self.learning_rate * db
        
        #predict probabilities 
    def predict_proba(self, X:np.ndarray):
        linear_model = np.dot(X, self.weights) + self.bias
        y_predicted = self._sigmoid(linear_model)
        return [y_predicted, 1 - y_predicted]
        
    #predict method to make predictions
    def predict(self, X:np.ndarray, threshold=0.5) -> np.ndarray:
        linear_model = np.dot(X,self.weights)+ self.bias
        y_predicted = self._sigmoid(linear_model)
        return (y_predicted >= threshold).astype(int)
    