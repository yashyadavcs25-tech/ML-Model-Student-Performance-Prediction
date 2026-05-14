"""
Model Training Pipeline
"""

from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import logging

logger = logging.getLogger(__name__)


class ModelTrainer:
    """Train and evaluate models"""
    
    def __init__(self, model, test_size=0.2, random_state=42):
        self.model = model
        self.test_size = test_size
        self.random_state = random_state
    
    def train_model(self, X, y):
        """Train model with train/test split"""
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=self.test_size, random_state=self.random_state
        )
        
        self.model.train(X_train, y_train)
        
        y_pred = self.model.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        
        logger.info(f"Model trained with accuracy: {accuracy:.4f}")
        
        return {
            'accuracy': accuracy,
            'model': self.model
        }


if __name__ == "__main__":
    print("Model Trainer Ready")
