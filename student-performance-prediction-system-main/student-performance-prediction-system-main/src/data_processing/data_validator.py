"""
Data Validation Module

Validates student data against defined rules.

"""

import pandas as pd
import numpy as np
from typing import Dict
import logging

logger = logging.getLogger(__name__)


class DataValidator:
    """Validate student performance data"""
    
    def __init__(self):
        self.validation_rules = {
            'age': {'min': 10, 'max': 25, 'type': 'numeric'},
            'attendance_rate': {'min': 0, 'max': 100, 'type': 'numeric'},
            'study_hours_per_week': {'min': 0, 'max': 168, 'type': 'numeric'},
            'previous_grade': {'min': 0, 'max': 100, 'type': 'numeric'},
            'assignment_score': {'min': 0, 'max': 100, 'type': 'numeric'},
            'test_score': {'min': 0, 'max': 100, 'type': 'numeric'},
            'final_grade': {'min': 0, 'max': 100, 'type': 'numeric'},
        }
        
        self.categorical_rules = {
            'gender': ['Male', 'Female', 'Other'],
            'parental_education': ['None', 'Primary', 'Secondary', 'Higher'],
            'parental_support': ['Low', 'Medium', 'High'],
            'extracurricular_activities': ['Yes', 'No'],
            'internet_access': ['Yes', 'No']
        }
    
    def validate(self, df: pd.DataFrame) -> Dict:
        """
        Validate entire dataset
        
        Returns:
            Dictionary with validation results
        """
        results = {
            'is_valid': True,
            'errors': [],
            'warnings': [],
            'stats': {}
        }
        
        required_cols = ['student_id', 'age', 'final_grade']
        missing_cols = [col for col in required_cols if col not in df.columns]
        if missing_cols:
            results['errors'].append(f"Missing required columns: {missing_cols}")
            results['is_valid'] = False
        
        for col, rules in self.validation_rules.items():
            if col in df.columns:
                out_of_range = df[
                    (df[col] < rules['min']) | (df[col] > rules['max'])
                ]
                if len(out_of_range) > 0:
                    results['warnings'].append(
                        f"{col}: {len(out_of_range)} values out of range"
                    )
        
        for col, valid_values in self.categorical_rules.items():
            if col in df.columns:
                invalid = df[~df[col].isin(valid_values + [np.nan])]
                if len(invalid) > 0:
                    results['warnings'].append(
                        f"{col}: {len(invalid)} invalid values"
                    )
        
        results['stats'] = {
            'total_rows': len(df),
            'total_columns': len(df.columns),
            'missing_values': int(df.isnull().sum().sum())
        }
        
        return results


if __name__ == "__main__":
    print("Data Validator Module Ready")
