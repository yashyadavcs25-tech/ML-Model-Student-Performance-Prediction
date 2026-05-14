"""
Configuration Module for Student Performance Prediction System

This module contains all configuration settings for the application including:
- Application settings
- Model parameters
- File paths
- Feature definitions
- Prediction categories

"""

import os
from pathlib import Path

# ============================================================================
# BASE DIRECTORIES
# ============================================================================

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Data directories
DATA_DIR = os.path.join(BASE_DIR, 'data')
RAW_DATA_DIR = os.path.join(DATA_DIR, 'raw')
PROCESSED_DATA_DIR = os.path.join(DATA_DIR, 'processed')
EXTERNAL_DATA_DIR = os.path.join(DATA_DIR, 'external')

# Model directory
MODELS_DIR = os.path.join(BASE_DIR, 'models')

# Logs directory
LOGS_DIR = os.path.join(BASE_DIR, 'logs')

# Create directories if they don't exist
for directory in [DATA_DIR, RAW_DATA_DIR, PROCESSED_DATA_DIR, 
                  EXTERNAL_DATA_DIR, MODELS_DIR, LOGS_DIR]:
    os.makedirs(directory, exist_ok=True)

# ============================================================================
# APPLICATION SETTINGS
# ============================================================================

class Config:
    """Main configuration class"""
    
    # Application settings
    APP_NAME = "Student Performance Prediction System"
    VERSION = "1.0.0"
    DEBUG = os.getenv('DEBUG', 'False') == 'True'
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    
    # Flask settings
    FLASK_HOST = os.getenv('FLASK_HOST', '0.0.0.0')
    FLASK_PORT = int(os.getenv('FLASK_PORT', 5000))
    
    # Upload settings
    UPLOAD_FOLDER = os.path.join(RAW_DATA_DIR)
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16 MB max file size
    ALLOWED_EXTENSIONS = {'csv', 'xlsx', 'xls'}


# ============================================================================
# DATABASE SETTINGS
# ============================================================================

class DatabaseConfig:
    """Database configuration"""
    
    # MySQL settings
    DB_HOST = os.getenv('DB_HOST', 'localhost')
    DB_PORT = int(os.getenv('DB_PORT', 3306))
    DB_USER = os.getenv('DB_USER', 'root')
    DB_PASSWORD = os.getenv('DB_PASSWORD', '')
    DB_NAME = os.getenv('DB_NAME', 'student_performance_db')
    
    # Connection string
    SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_POOL_SIZE = 10
    SQLALCHEMY_MAX_OVERFLOW = 20


# ============================================================================
# MODEL CONFIGURATION
# ============================================================================

class ModelConfig:
    """Machine learning model configuration"""
    
    # Test/train split
    TEST_SIZE = 0.2
    RANDOM_STATE = 42
    
    # Cross-validation
    CV_FOLDS = 5
    
    # Model parameters
    LINEAR_REGRESSION_PARAMS = {
        'fit_intercept': True,
        'normalize': False
    }
    
    DECISION_TREE_PARAMS = {
        'max_depth': 10,
        'min_samples_split': 20,
        'min_samples_leaf': 10,
        'random_state': RANDOM_STATE
    }
    
    RANDOM_FOREST_PARAMS = {
        'n_estimators': 100,
        'max_depth': 15,
        'min_samples_split': 20,
        'min_samples_leaf': 10,
        'random_state': RANDOM_STATE,
        'n_jobs': -1
    }
    
    XGBOOST_PARAMS = {
        'n_estimators': 100,
        'max_depth': 6,
        'learning_rate': 0.1,
        'random_state': RANDOM_STATE,
        'n_jobs': -1
    }
    
    # Model file names
    MODEL_FILES = {
        'linear_regression': 'linear_regression_model.pkl',
        'decision_tree': 'decision_tree_model.pkl',
        'random_forest': 'random_forest_model.pkl',
        'xgboost': 'xgboost_model.pkl',
        'scaler': 'feature_scaler.pkl',
        'encoder': 'label_encoder.pkl'
    }


# ============================================================================
# FEATURE CONFIGURATION
# ============================================================================

class FeatureConfig:
    """Feature engineering configuration"""
    
    # Expected columns in input data
    REQUIRED_COLUMNS = [
        'student_id',
        'gender',
        'age',
        'attendance_rate',
        'study_hours_per_week',
        'previous_grade',
        'assignment_score',
        'test_score',
        'parental_education',
        'parental_support',
        'extracurricular_activities',
        'internet_access',
        'final_grade'
    ]
    
    # Numerical features
    NUMERICAL_FEATURES = [
        'age',
        'attendance_rate',
        'study_hours_per_week',
        'previous_grade',
        'assignment_score',
        'test_score'
    ]
    
    # Categorical features
    CATEGORICAL_FEATURES = [
        'gender',
        'parental_education',
        'parental_support',
        'extracurricular_activities',
        'internet_access'
    ]
    
    # Target variable
    TARGET_COLUMN = 'final_grade'
    
    # Performance categories
    PERFORMANCE_CATEGORIES = {
        'At Risk': (0, 50),      # 0-50
        'Average': (50, 75),     # 50-75
        'Excellent': (75, 100)   # 75-100
    }
    
    # Feature importance threshold
    FEATURE_IMPORTANCE_THRESHOLD = 0.01


# ============================================================================
# DATA VALIDATION RULES
# ============================================================================

class ValidationConfig:
    """Data validation configuration"""
    
    # Value ranges
    AGE_RANGE = (10, 25)
    ATTENDANCE_RANGE = (0, 100)
    STUDY_HOURS_RANGE = (0, 168)  # Maximum hours in a week
    GRADE_RANGE = (0, 100)
    SCORE_RANGE = (0, 100)
    
    # Categorical valid values
    VALID_GENDER = ['Male', 'Female', 'Other']
    VALID_EDUCATION_LEVELS = ['None', 'Primary', 'Secondary', 'Higher']
    VALID_SUPPORT_LEVELS = ['Low', 'Medium', 'High']
    VALID_BINARY = ['Yes', 'No', 'yes', 'no', 'Y', 'N', True, False]
    
    # Missing value threshold (percentage)
    MAX_MISSING_PERCENTAGE = 30


# ============================================================================
# LOGGING CONFIGURATION
# ============================================================================

class LogConfig:
    """Logging configuration"""
    
    # Log file paths
    APP_LOG_FILE = os.path.join(LOGS_DIR, 'application.log')
    ERROR_LOG_FILE = os.path.join(LOGS_DIR, 'errors.log')
    MODEL_LOG_FILE = os.path.join(LOGS_DIR, 'model_training.log')
    
    # Log format
    LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    DATE_FORMAT = '%Y-%m-%d %H:%M:%S'
    
    # Log level
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    
    # Maximum log file size (bytes)
    MAX_LOG_SIZE = 10 * 1024 * 1024  # 10 MB
    
    # Number of backup files
    BACKUP_COUNT = 5


# ============================================================================
# KAGGLE API CONFIGURATION
# ============================================================================

class KaggleConfig:
    """Kaggle API configuration"""
    
    # Kaggle credentials (should be set in environment variables)
    KAGGLE_USERNAME = os.getenv('KAGGLE_USERNAME', '')
    KAGGLE_KEY = os.getenv('KAGGLE_KEY', '')
    
    # Default dataset
    DEFAULT_DATASET = 'spscientist/students-performance-in-exams'
    
    # Download path
    KAGGLE_DOWNLOAD_PATH = EXTERNAL_DATA_DIR


# ============================================================================
# VISUALIZATION SETTINGS
# ============================================================================

class VisualizationConfig:
    """Visualization configuration"""
    
    # Figure size
    FIGURE_SIZE = (12, 8)
    
    # Color palette
    COLOR_PALETTE = 'viridis'
    
    # Style
    PLOT_STYLE = 'seaborn-v0_8-darkgrid'
    
    # DPI for saved figures
    FIGURE_DPI = 300
    
    # Output format
    OUTPUT_FORMAT = 'png'


# ============================================================================
# API SETTINGS
# ============================================================================

class APIConfig:
    """API configuration"""
    
    # API version
    API_VERSION = 'v1'
    
    # Rate limiting
    RATE_LIMIT = '100 per hour'
    
    # Response formats
    DEFAULT_RESPONSE_FORMAT = 'json'
    
    # Pagination
    DEFAULT_PAGE_SIZE = 20
    MAX_PAGE_SIZE = 100


# ============================================================================
# EXPORT CONFIGURATION
# ============================================================================

# Main configuration object
app_config = Config()
db_config = DatabaseConfig()
model_config = ModelConfig()
feature_config = FeatureConfig()
validation_config = ValidationConfig()
log_config = LogConfig()
kaggle_config = KaggleConfig()
viz_config = VisualizationConfig()
api_config = APIConfig()


# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

def get_config(config_name='default'):
    """
    Get configuration based on environment
    
    Args:
        config_name (str): Configuration name ('development', 'testing', 'production')
    
    Returns:
        Config: Configuration object
    """
    configs = {
        'development': Config,
        'testing': Config,
        'production': Config,
        'default': Config
    }
    return configs.get(config_name, Config)


def update_config_from_file(filepath):
    """
    Update configuration from JSON file
    
    Args:
        filepath (str): Path to configuration JSON file
    """
    import json
    
    if os.path.exists(filepath):
        with open(filepath, 'r') as f:
            config_data = json.load(f)
        
        # Update configuration values
        for key, value in config_data.items():
            if hasattr(Config, key):
                setattr(Config, key, value)


if __name__ == "__main__":
    print("Configuration Module Loaded Successfully")
    print(f"Base Directory: {BASE_DIR}")
    print(f"Data Directory: {DATA_DIR}")
    print(f"Models Directory: {MODELS_DIR}")
    print(f"Application: {Config.APP_NAME} v{Config.VERSION}")
