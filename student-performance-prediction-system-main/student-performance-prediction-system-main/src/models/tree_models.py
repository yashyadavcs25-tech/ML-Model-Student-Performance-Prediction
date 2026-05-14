"""
Tree-based Models (Decision Tree, Random Forest)
"""

from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from .base_model import BaseModel


class DecisionTreeModel(BaseModel):
    """Decision Tree implementation"""
    
    def __init__(self, **params):
        super().__init__('Decision Tree')
        self.model = DecisionTreeClassifier(**params)
    
    def train(self, X_train, y_train):
        self.model.fit(X_train, y_train)
        self.is_trained = True
        return self
    
    def predict(self, X):
        return self.model.predict(X)


class RandomForestModel(BaseModel):
    """Random Forest implementation"""
    
    def __init__(self, **params):
        super().__init__('Random Forest')
        self.model = RandomForestClassifier(**params)
    
    def train(self, X_train, y_train):
        self.model.fit(X_train, y_train)
        self.is_trained = True
        return self
    
    def predict(self, X):
        return self.model.predict(X)
    
    def get_feature_importance(self):
        return self.model.feature_importances_


if __name__ == "__main__":
    print("Tree Models Ready")
