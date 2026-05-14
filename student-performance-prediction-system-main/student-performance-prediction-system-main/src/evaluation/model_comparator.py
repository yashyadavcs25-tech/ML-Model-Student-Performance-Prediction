"""
Model Comparison Tools
"""

import pandas as pd


class ModelComparator:
    """Compare multiple models"""
    
    def __init__(self):
        self.results = []
    
    def add_result(self, model_name, metrics):
        """Add model result"""
        result = {'model': model_name}
        result.update(metrics)
        self.results.append(result)
    
    def get_comparison_df(self):
        """Get comparison as DataFrame"""
        return pd.DataFrame(self.results)
    
    def get_best_model(self, metric='accuracy'):
        """Get best model based on metric"""
        df = self.get_comparison_df()
        best_idx = df[metric].idxmax()
        return df.loc[best_idx, 'model']


if __name__ == "__main__":
    print("Model Comparator Ready")
