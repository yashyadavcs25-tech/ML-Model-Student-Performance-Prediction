"""
Base Model Class

All ML models inherit from this class.
"""

from abc import ABC, abstractmethod
import joblib


class BaseModel(ABC):
    """Abstract base class for all models"""
    
    def __init__(self, model_name):
        self.model_name = model_name
        self.model = None
        self.is_trained = False
    
    @abstractmethod
    def train(self, X_train, y_train):
        """Train the model"""
        pass
    
    @abstractmethod
    def predict(self, X):
        """Make predictions"""
        pass
    
    def save(self, filepath):
        """Save model to file"""
        joblib.dump(self.model, filepath)
    
    def load(self, filepath):
        """Load model from file"""
        self.model = joblib.load(filepath)
        self.is_trained = True


if __name__ == "__main__":
    print("Base Model Class Ready")
