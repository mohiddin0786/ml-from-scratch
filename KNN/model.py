<<<<<<< HEAD
import numpy as np

class KNNeighbors:
    def __init__(self, k=3):
        if k <= 0:
            raise ValueError("k must be a positive integer")
        self.k = k
        self.X_train = None
        self.y_train = None
    
    def fit (self, X: np.ndarray, y: np.ndarray):
        self.X_train = X
        self.y_train = y
    def _euclidean_distance(self, a: np.ndarray, b: np.ndarray) -> float:
        return np.sqrt(np.sum((a - b) ** 2))
    
    def predict(self, X: np.ndarray) -> np.ndarray:
        if self.X_train is None or self.y_train is None:
            raise ValueError("Model has not been fitted yet.")
        predictions = [
            self._predict_single(x) for x in X
        ]
        return np.array(predictions)
    def _predict_single(self, x: np.ndarray) -> int:
        distances = [self._euclidean_distance(x, x_train) for x_train in self.X_train]
        k_indices = np.argsort(distances)[:self.k]
        k_nearest_labels = [self.y_train[i] for i in k_indices]
        values, counts = np.unique(k_nearest_labels, return_counts=True)
        return values[np.argmax(counts)]

=======
import numpy as np

class KNNeighbors:
    def __init__(self, k=3):
        if k <= 0:
            raise ValueError("k must be a positive integer")
        self.k = k
        self.X_train = None
        self.y_train = None
    
    def fit (self, X: np.ndarray, y: np.ndarray):
        self.X_train = X
        self.y_train = y
    def _euclidean_distance(self, a: np.ndarray, b: np.ndarray) -> float:
        return np.sqrt(np.sum((a - b) ** 2))
    
    def predict(self, X: np.ndarray) -> np.ndarray:
        if self.X_train is None or self.y_train is None:
            raise ValueError("Model has not been fitted yet.")
        predictions = [
            self._predict_single(x) for x in X
        ]
        return np.array(predictions)
    def _predict_single(self, x: np.ndarray) -> int:
        distances = [self._euclidean_distance(x, x_train) for x_train in self.X_train]
        k_indices = np.argsort(distances)[:self.k]
        k_nearest_labels = [self.y_train[i] for i in k_indices]
        values, counts = np.unique(k_nearest_labels, return_counts=True)
        return values[np.argmax(counts)]

>>>>>>> aa98ef39468e08d2fc18dfa6d739580555ecbb22
    