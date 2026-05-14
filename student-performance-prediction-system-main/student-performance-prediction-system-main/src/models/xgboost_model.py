"""
XGBoost Model
"""

import xgboost as xgb
from .base_model import BaseModel


class XGBoostModel(BaseModel):
    """XGBoost implementation"""
    
    def __init__(self, **params):
        super().__init__('XGBoost')
        self.model = xgb.XGBClassifier(**params)
    
    def train(self, X_train, y_train):
        self.model.fit(X_train, y_train)
        self.is_trained = True
        return self
    
    def predict(self, X):
        return self.model.predict(X)
    
    def predict_proba(self, X):
        return self.model.predict_proba(X)


if __name__ == "__main__":
    print("XGBoost Model Ready")
