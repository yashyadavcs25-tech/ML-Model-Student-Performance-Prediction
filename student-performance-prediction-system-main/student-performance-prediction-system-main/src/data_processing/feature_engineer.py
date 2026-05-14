"""
Feature Engineering Module

Create new features from existing student data.

Author: Development Team
Date: November 2025
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from typing import Tuple
import logging

logger = logging.getLogger(__name__)


def create_features(df: pd.DataFrame) -> pd.DataFrame:
    """Create all engineered features"""
    logger.info("Starting feature engineering")
    
    df_feat = df.copy()
    df_feat = create_performance_category(df_feat)
    df_feat = create_study_intensity(df_feat)
    df_feat = create_engagement_score(df_feat)
    df_feat = create_attendance_category(df_feat)
    df_feat = create_grade_improvement(df_feat)
    
    logger.info(f"Feature engineering complete. New shape: {df_feat.shape}")
    return df_feat


def create_performance_category(df: pd.DataFrame) -> pd.DataFrame:
    """
    Categorize students based on final grade
    - At Risk: 0-50
    - Average: 50-75  
    - Excellent: 75-100
    """
    df_cat = df.copy()
    
    if 'final_grade' in df_cat.columns:
        def categorize(grade):
            if pd.isna(grade):
                return 'Unknown'
            elif grade < 50:
                return 'At Risk'
            elif grade < 75:
                return 'Average'
            else:
                return 'Excellent'
        
        df_cat['performance_category'] = df_cat['final_grade'].apply(categorize)
        logger.info("Created performance_category feature")
    
    return df_cat


def create_study_intensity(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate study hours per grade point"""
    df_intensity = df.copy()
    
    if 'study_hours_per_week' in df_intensity.columns and 'previous_grade' in df_intensity.columns:
        df_intensity['study_intensity'] = (
            df_intensity['study_hours_per_week'] / 
            (df_intensity['previous_grade'] + 1)
        )
        logger.info("Created study_intensity feature")
    
    return df_intensity


def create_engagement_score(df: pd.DataFrame) -> pd.DataFrame:
    """
    Create overall engagement score
    Factors: Attendance (40%), Assignment (30%), Study hours (20%), Extracurricular (10%)
    """
    df_engage = df.copy()
    engagement = 0
    
    if 'attendance_rate' in df_engage.columns:
        engagement += df_engage['attendance_rate'] * 0.4
    
    if 'assignment_score' in df_engage.columns:
        engagement += df_engage['assignment_score'] * 0.3
    
    if 'study_hours_per_week' in df_engage.columns:
        normalized_hours = (df_engage['study_hours_per_week'] / 40) * 100
        normalized_hours = normalized_hours.clip(0, 100)
        engagement += normalized_hours * 0.2
    
    if 'extracurricular_activities' in df_engage.columns:
        extra_score = df_engage['extracurricular_activities'].map({
            'Yes': 100, 'yes': 100, 'Y': 100,
            'No': 0, 'no': 0, 'N': 0
        }).fillna(0)
        engagement += extra_score * 0.1
    
    df_engage['engagement_score'] = engagement
    logger.info("Created engagement_score feature")
    
    return df_engage


def create_attendance_category(df: pd.DataFrame) -> pd.DataFrame:
    """Categorize attendance rate: Low (<70%), Medium (70-85%), High (>85%)"""
    df_att = df.copy()
    
    if 'attendance_rate' in df_att.columns:
        def categorize_attendance(rate):
            if pd.isna(rate):
                return 'Unknown'
            elif rate < 70:
                return 'Low'
            elif rate < 85:
                return 'Medium'
            else:
                return 'High'
        
        df_att['attendance_category'] = df_att['attendance_rate'].apply(categorize_attendance)
        logger.info("Created attendance_category feature")
    
    return df_att


def create_grade_improvement(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate improvement from previous grade"""
    df_improve = df.copy()
    
    if 'final_grade' in df_improve.columns and 'previous_grade' in df_improve.columns:
        df_improve['grade_improvement'] = (
            df_improve['final_grade'] - df_improve['previous_grade']
        )
        
        def categorize_improvement(improvement):
            if pd.isna(improvement):
                return 'Unknown'
            elif improvement < -10:
                return 'Declined'
            elif improvement < 5:
                return 'Stable'
            else:
                return 'Improved'
        
        df_improve['improvement_category'] = df_improve['grade_improvement'].apply(
            categorize_improvement
        )
        
        logger.info("Created grade_improvement features")
    
    return df_improve


def encode_categorical_features(df: pd.DataFrame, method: str = 'onehot') -> Tuple[pd.DataFrame, dict]:
    """Encode categorical variables"""
    df_encoded = df.copy()
    encoders = {}
    
    categorical_cols = df_encoded.select_dtypes(include=['object']).columns
    
    if method == 'onehot':
        df_encoded = pd.get_dummies(df_encoded, columns=categorical_cols, drop_first=True)
        logger.info(f"One-hot encoded {len(categorical_cols)} categorical features")
    
    return df_encoded, encoders


def scale_numerical_features(df: pd.DataFrame) -> Tuple[pd.DataFrame, StandardScaler]:
    """Scale numerical features"""
    df_scaled = df.copy()
    numerical_cols = df_scaled.select_dtypes(include=[np.number]).columns
    
    scaler = StandardScaler()
    df_scaled[numerical_cols] = scaler.fit_transform(df_scaled[numerical_cols])
    
    logger.info(f"Scaled {len(numerical_cols)} numerical features")
    
    return df_scaled, scaler


if __name__ == "__main__":
    print("Feature Engineering Module Ready")
