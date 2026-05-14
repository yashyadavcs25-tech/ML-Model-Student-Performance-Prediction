"""
Statistical Analysis Module

Provides statistical analysis functions for student data.
"""

import pandas as pd
import numpy as np
from scipy import stats


def descriptive_statistics(df):
    """Generate descriptive statistics"""
    return df.describe()


def correlation_analysis(df):
    """Calculate correlations"""
    numerical_cols = df.select_dtypes(include=[np.number]).columns
    return df[numerical_cols].corr()


def hypothesis_testing(df, col1, col2):
    """Perform t-test between two columns"""
    t_stat, p_value = stats.ttest_ind(df[col1].dropna(), df[col2].dropna())
    return {'t_statistic': t_stat, 'p_value': p_value}


if __name__ == "__main__":
    print("Statistical Analysis Module Ready")
