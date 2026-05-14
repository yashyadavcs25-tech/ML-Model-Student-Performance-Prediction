"""
Linear Regression Model
"""

from sklearn.linear_model import LinearRegression
from .base_model import BaseModel


class LinearRegressionModel(BaseModel):
    """Linear Regression implementation"""
    
    def __init__(self, **params):
        super().__init__('Linear Regression')
        self.model = LinearRegression(**params)
    
    def train(self, X_train, y_train):
        self.model.fit(X_train, y_train)
        self.is_trained = True
        return self
    
    def predict(self, X):
        return self.model.predict(X)
    
    def get_coefficients(self):
        return self.model.coef_


if __name__ == "__main__":
    print("Linear Regression Model Ready")
