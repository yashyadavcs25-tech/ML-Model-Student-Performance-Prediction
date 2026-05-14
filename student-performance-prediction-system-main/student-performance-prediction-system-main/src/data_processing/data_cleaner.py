"""
Data Cleaning Module

This module provides functions for cleaning and preprocessing student data.

"""

import pandas as pd
import numpy as np
from typing import Optional, List, Dict
import logging

logger = logging.getLogger(__name__)


def clean_data(df: pd.DataFrame, strategy: str = 'default') -> pd.DataFrame:
    """
    Main data cleaning function
    
    Args:
        df: Input DataFrame
        strategy: Cleaning strategy ('default', 'strict', 'lenient')
    
    Returns:
        Cleaned DataFrame
    """
    logger.info(f"Starting data cleaning with strategy: {strategy}")
    
    df_clean = df.copy()
    df_clean = standardize_columns(df_clean)
    df_clean = handle_missing_values(df_clean, strategy)
    
    initial_rows = len(df_clean)
    df_clean = df_clean.drop_duplicates()
    removed_dupes = initial_rows - len(df_clean)
    if removed_dupes > 0:
        logger.info(f"Removed {removed_dupes} duplicate rows")
    
    df_clean = validate_data_types(df_clean)
    
    if strategy in ['default', 'strict']:
        df_clean = remove_outliers(df_clean)
    
    logger.info(f"Cleaning complete. Final shape: {df_clean.shape}")
    
    return df_clean


def handle_missing_values(df: pd.DataFrame, strategy: str = 'default') -> pd.DataFrame:
    """Handle missing values in the dataset"""
    df_filled = df.copy()
    
    missing_count = df_filled.isnull().sum().sum()
    logger.info(f"Found {missing_count} missing values")
    
    if missing_count == 0:
        return df_filled
    
    if strategy == 'strict':
        df_filled = df_filled.dropna()
        logger.info(f"Dropped rows with missing values. New shape: {df_filled.shape}")
    else:
        numerical_cols = df_filled.select_dtypes(include=[np.number]).columns
        for col in numerical_cols:
            if df_filled[col].isnull().any():
                mean_val = df_filled[col].mean()
                df_filled[col].fillna(mean_val, inplace=True)
                logger.info(f"Filled {col} with mean: {mean_val:.2f}")
        
        categorical_cols = df_filled.select_dtypes(include=['object']).columns
        for col in categorical_cols:
            if df_filled[col].isnull().any():
                mode_val = df_filled[col].mode()[0] if len(df_filled[col].mode()) > 0 else 'Unknown'
                df_filled[col].fillna(mode_val, inplace=True)
                logger.info(f"Filled {col} with mode: {mode_val}")
    
    return df_filled


def remove_outliers(df: pd.DataFrame, method: str = 'iqr', threshold: float = 1.5) -> pd.DataFrame:
    """Remove outliers from numerical columns"""
    df_clean = df.copy()
    initial_rows = len(df_clean)
    
    numerical_cols = df_clean.select_dtypes(include=[np.number]).columns
    
    if method == 'iqr':
        for col in numerical_cols:
            Q1 = df_clean[col].quantile(0.25)
            Q3 = df_clean[col].quantile(0.75)
            IQR = Q3 - Q1
            
            lower_bound = Q1 - threshold * IQR
            upper_bound = Q3 + threshold * IQR
            
            df_clean = df_clean[
                (df_clean[col] >= lower_bound) & 
                (df_clean[col] <= upper_bound)
            ]
    
    removed = initial_rows - len(df_clean)
    if removed > 0:
        logger.info(f"Removed {removed} outlier rows using {method} method")
    
    return df_clean


def standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Standardize column names"""
    df_std = df.copy()
    df_std.columns = df_std.columns.str.lower().str.replace(' ', '_')
    logger.info(f"Standardized {len(df_std.columns)} column names")
    return df_std


def validate_data_types(df: pd.DataFrame) -> pd.DataFrame:
    """Ensure columns have correct data types"""
    df_typed = df.copy()
    
    numerical_cols = [
        'age', 'attendance_rate', 'study_hours_per_week',
        'previous_grade', 'assignment_score', 'test_score', 'final_grade'
    ]
    
    categorical_cols = [
        'gender', 'parental_education', 'parental_support',
        'extracurricular_activities', 'internet_access'
    ]
    
    for col in numerical_cols:
        if col in df_typed.columns:
            try:
                df_typed[col] = pd.to_numeric(df_typed[col], errors='coerce')
            except Exception as e:
                logger.warning(f"Could not convert {col} to numeric: {e}")
    
    for col in categorical_cols:
        if col in df_typed.columns:
            df_typed[col] = df_typed[col].astype(str)
    
    logger.info("Data types validated")
    
    return df_typed


if __name__ == "__main__":
    print("Data Cleaner Module Ready")
