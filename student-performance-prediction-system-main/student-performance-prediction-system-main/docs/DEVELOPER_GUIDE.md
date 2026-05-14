    # Student Performance Prediction System
    ## DEVELOPER GUIDE

    **For:** Developers, Contributors, Maintainers

    ---

    ## Table of Contents

    1. [Introduction](#1-introduction)
    2. [Architecture Overview](#2-architecture-overview)
    3. [Setup Development Environment](#3-setup-development-environment)
    4. [Project Structure](#4-project-structure)
    5. [Module Documentation](#5-module-documentation)
    6. [Development Workflow](#6-development-workflow)
    7. [Code Standards](#7-code-standards)
    8. [Testing](#8-testing)
    9. [API Reference](#9-api-reference)
    10. [Database Schema](#10-database-schema)
    11. [Deployment](#11-deployment)
    12. [Contributing](#12-contributing)

    ---

    ## 1. Introduction

    ### 1.1 Purpose

    This guide provides comprehensive information for developers who want to:
    - Understand the system architecture
    - Contribute to the project
    - Extend functionality
    - Maintain and debug the system

    ### 1.2 Prerequisites

    **Required Knowledge:**
    - Python 3.8+ programming
    - Machine learning basics (scikit-learn)
    - SQL and database concepts
    - Web development (Flask basics)
    - Git version control

    **Recommended Knowledge:**
    - Data science with pandas/numpy
    - RESTful API design
    - Docker (for deployment)
    - Testing with pytest

    ---

    ## 2. Architecture Overview

    ### 2.1 System Architecture

    ```
    ┌─────────────────────────────────────────────────────────┐
    │                    User Interface                        │
    │              (Flask Web Application)                     │
    └────────────────────┬────────────────────────────────────┘
                        │
    ┌────────────────────▼────────────────────────────────────┐
    │                  API Layer                               │
    │         (Routes, Request Handling)                       │
    └──┬──────────────┬──────────────┬──────────────┬─────────┘
    │              │              │              │
    │              │              │              │
    ▼              ▼              ▼              ▼
    ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐
    │   Data   │  │   Model  │  │Prediction│  │   EDA    │
    │Processing│  │ Training │  │  Engine  │  │  Module  │
    └────┬─────┘  └────┬─────┘  └────┬─────┘  └────┬─────┘
        │             │             │             │
        └─────────────┴─────────────┴─────────────┘
                        │
        ┌──────────────▼──────────────┐
        │      Data Storage            │
        │   (MySQL / File System)      │
        └──────────────────────────────┘
    ```

    ### 2.2 Design Patterns Used

    1. **MVC Pattern**: Separation of Model, View, Controller
    2. **Factory Pattern**: Model creation and selection
    3. **Singleton Pattern**: Database connection management
    4. **Strategy Pattern**: Multiple ML algorithms
    5. **Decorator Pattern**: Logging and timing functions

    ### 2.3 Technology Stack

    **Backend:**
    - Python 3.8+
    - Flask (Web Framework)
    - SQLAlchemy (ORM)
    - pandas/numpy (Data Processing)

    **Machine Learning:**
    - scikit-learn (ML Algorithms)
    - XGBoost (Gradient Boosting)

    **Database:**
    - MySQL 5.7+ (Primary Storage)
    - SQLite (Development/Testing)

    **Frontend:**
    - HTML5/CSS3
    - JavaScript (Vanilla)
    - Bootstrap 5

    ---

    ## 3. Setup Development Environment

    ### 3.1 IDE Setup (PyCharm)

    #### Step 1: Install PyCharm
    1. Download PyCharm Professional or Community
    2. Install and open PyCharm

    #### Step 2: Open Project
    ```
    File → Open → Select project directory
    ```

    #### Step 3: Configure Python Interpreter
    ```
    File → Settings → Project → Python Interpreter
    Click gear icon → Add → Virtual Environment
    Select Python 3.8+
    ```

    #### Step 4: Install Dependencies
    ```
    Terminal (in PyCharm): pip install -r requirements.txt
    ```

    ### 3.2 Virtual Environment

    ```bash
    # Create virtual environment
    python -m venv venv

    # Activate
    # Windows:
    venv\Scripts\activate
    # macOS/Linux:
    source venv/bin/activate

    # Install dependencies
    pip install -r requirements.txt

    # Deactivate when done
    deactivate
    ```

    ### 3.3 Environment Variables

    Create `.env` file in project root:

    ```bash
    # Copy template
    cp .env.example .env

    # Edit with your configuration
    nano .env  # or use any text editor
    ```

    ### 3.4 Database Setup

    ```bash
    # Start MySQL service
    # Windows: Services → MySQL → Start
    # macOS: brew services start mysql
    # Linux: sudo systemctl start mysql

    # Initialize database
    python scripts/setup_database.py

    # Verify
    mysql -u root -p
    USE student_performance_db;
    SHOW TABLES;
    ```

    ---

    ## 4. Project Structure

    ### 4.1 Directory Layout

    ```
    student_performance_prediction/
    │
    ├── config/                          # Configuration files
    │   ├── __init__.py
    │   ├── config.py                   # Main configuration
    │   └── database_config.py          # Database setup
    │
    ├── data/                           # Data storage
    │   ├── raw/                        # Raw input data
    │   ├── processed/                  # Processed data
    │   └── external/                   # External datasets
    │
    ├── src/                            # Source code
    │   ├── data_processing/            # Data processing module
    │   │   ├── data_cleaner.py        # Data cleaning
    │   │   ├── feature_engineer.py    # Feature engineering
    │   │   └── data_validator.py      # Data validation
    │   │
    │   ├── eda/                        # Exploratory Data Analysis
    │   │   ├── statistical_analysis.py
    │   │   └── visualization.py
    │   │
    │   ├── models/                     # ML models
    │   │   ├── base_model.py          # Base model class
    │   │   ├── linear_model.py        # Linear Regression
    │   │   ├── tree_models.py         # Decision Tree/Random Forest
    │   │   ├── xgboost_model.py       # XGBoost
    │   │   └── model_trainer.py       # Training pipeline
    │   │
    │   ├── evaluation/                 # Model evaluation
    │   │   ├── metrics.py             # Evaluation metrics
    │   │   └── model_comparator.py    # Model comparison
    │   │
    │   ├── prediction/                 # Prediction module
    │   │   └── predictor.py           # Prediction engine
    │   │
    │   └── utils/                      # Utility functions
    │       ├── logger.py              # Logging
    │       ├── file_handler.py        # File operations
    │       └── database.py            # Database utilities
    │
    ├── web_app/                        # Flask web application
    │   ├── app.py                     # Main Flask app
    │   ├── routes.py                  # API routes
    │   ├── forms.py                   # Web forms
    │   ├── templates/                 # HTML templates
    │   └── static/                    # CSS/JS/Images
    │
    ├── notebooks/                      # Jupyter notebooks
    │   ├── 01_data_exploration.ipynb
    │   ├── 02_feature_engineering.ipynb
    │   ├── 03_model_training.ipynb
    │   └── 04_model_evaluation.ipynb
    │
    ├── tests/                          # Unit tests
    │   ├── test_data_processing.py
    │   ├── test_models.py
    │   └── test_prediction.py
    │
    ├── scripts/                        # Utility scripts
    │   ├── setup_database.py
    │   ├── download_kaggle_data.py
    │   └── train_model.py
    │
    ├── models/                         # Saved models
    ├── logs/                           # Application logs
    ├── docs/                           # Documentation
    ├── requirements.txt                # Dependencies
    └── README.md                       # Project overview
    ```

    ### 4.2 Module Responsibilities

    | Module | Responsibility |
    |--------|----------------|
    | **config** | Application configuration and settings |
    | **data** | Data storage and management |
    | **src/data_processing** | Data cleaning and preprocessing |
    | **src/eda** | Exploratory data analysis and visualization |
    | **src/models** | Machine learning model implementations |
    | **src/evaluation** | Model performance evaluation |
    | **src/prediction** | Prediction generation |
    | **src/utils** | Common utilities and helpers |
    | **web_app** | Web interface and API |
    | **tests** | Unit and integration tests |
    | **scripts** | Command-line utilities |

    ---

    ## 5. Module Documentation

    ### 5.1 Configuration Module

    **File:** `config/config.py`

    **Purpose:** Centralized configuration management

    **Key Classes:**

    ```python
    class Config:
        """Main application configuration"""
        APP_NAME = "Student Performance Prediction System"
        VERSION = "1.0.0"
        DEBUG = False
        SECRET_KEY = "your-secret-key"
        
    class DatabaseConfig:
        """Database configuration"""
        DB_HOST = "localhost"
        DB_PORT = 3306
        DB_NAME = "student_performance_db"
        
    class ModelConfig:
        """ML model configuration"""
        TEST_SIZE = 0.2
        RANDOM_STATE = 42
        CV_FOLDS = 5
    ```

    **Usage:**

    ```python
    from config.config import Config, ModelConfig

    app_name = Config.APP_NAME
    test_size = ModelConfig.TEST_SIZE
    ```

    ### 5.2 Data Processing Module

    **File:** `src/data_processing/data_cleaner.py`

    **Purpose:** Clean and preprocess raw data

    **Key Functions:**

    ```python
    def clean_data(df):
        """
        Clean raw data
        
        Args:
            df (pd.DataFrame): Raw data
        
        Returns:
            pd.DataFrame: Cleaned data
        """
        # Implementation
        pass

    def handle_missing_values(df, strategy='mean'):
        """Handle missing values"""
        pass

    def remove_outliers(df, columns, method='iqr'):
        """Remove outliers from data"""
        pass
    ```

    **Usage Example:**

    ```python
    import pandas as pd
    from src.data_processing.data_cleaner import clean_data

    # Load raw data
    df = pd.read_csv('data/raw/students.csv')

    # Clean data
    df_clean = clean_data(df)
    ```

    ### 5.3 Feature Engineering Module

    **File:** `src/data_processing/feature_engineer.py`

    **Key Functions:**

    ```python
    def create_features(df):
        """
        Create derived features
        
        Args:
            df (pd.DataFrame): Input data
        
        Returns:
            pd.DataFrame: Data with new features
        """
        # Examples:
        # - Attendance category (Low/Medium/High)
        # - Study intensity (hours per grade)
        # - Parental involvement score
        pass

    def encode_categorical(df, columns):
        """Encode categorical variables"""
        pass

    def scale_numerical(df, columns, scaler_type='standard'):
        """Scale numerical features"""
        pass
    ```

    ### 5.4 Model Module

    **File:** `src/models/base_model.py`

    **Base Model Class:**

    ```python
    class BaseModel:
        """
        Base class for all ML models
        
        All model implementations should inherit from this class.
        """
        
        def __init__(self, model_name, **params):
            self.model_name = model_name
            self.params = params
            self.model = None
            self.is_trained = False
        
        def train(self, X_train, y_train):
            """Train the model"""
            raise NotImplementedError
        
        def predict(self, X):
            """Make predictions"""
            raise NotImplementedError
        
        def evaluate(self, X_test, y_test):
            """Evaluate model performance"""
            raise NotImplementedError
        
        def save_model(self, filepath):
            """Save trained model"""
            raise NotImplementedError
        
        def load_model(self, filepath):
            """Load trained model"""
            raise NotImplementedError
    ```

    **Implementation Example:**

    ```python
    from src.models.base_model import BaseModel
    from sklearn.ensemble import RandomForestClassifier
    import joblib

    class RandomForestModel(BaseModel):
        """Random Forest implementation"""
        
        def __init__(self, **params):
            super().__init__('RandomForest', **params)
            self.model = RandomForestClassifier(**params)
        
        def train(self, X_train, y_train):
            """Train Random Forest"""
            self.model.fit(X_train, y_train)
            self.is_trained = True
            return self
        
        def predict(self, X):
            """Make predictions"""
            if not self.is_trained:
                raise ValueError("Model not trained yet")
            return self.model.predict(X)
        
        def evaluate(self, X_test, y_test):
            """Evaluate model"""
            from sklearn.metrics import accuracy_score, precision_score
            
            y_pred = self.predict(X_test)
            
            metrics = {
                'accuracy': accuracy_score(y_test, y_pred),
                'precision': precision_score(y_test, y_pred, average='weighted')
            }
            
            return metrics
        
        def save_model(self, filepath):
            """Save model"""
            joblib.dump(self.model, filepath)
        
        def load_model(self, filepath):
            """Load model"""
            self.model = joblib.load(filepath)
            self.is_trained = True
    ```

    ### 5.5 Prediction Module

    **File:** `src/prediction/predictor.py`

    **Main Class:**

    ```python
    class StudentPerformancePredictor:
        """
        Main prediction class
        
        Handles loading models and making predictions
        """
        
        def __init__(self, model_path=None):
            self.model = None
            self.scaler = None
            self.encoder = None
            
            if model_path:
                self.load_model(model_path)
        
        def load_model(self, model_path):
            """Load trained model"""
            import joblib
            self.model = joblib.load(model_path)
        
        def preprocess_input(self, student_data):
            """Preprocess input data"""
            # Apply same preprocessing as training
            pass
        
        def predict_performance(self, student_data):
            """
            Predict student performance
            
            Args:
                student_data (dict or pd.DataFrame): Student information
            
            Returns:
                dict: Prediction results
            """
            # Preprocess
            X = self.preprocess_input(student_data)
            
            # Predict
            prediction = self.model.predict(X)[0]
            probability = self.model.predict_proba(X)[0]
            
            # Map to categories
            categories = ['At Risk', 'Average', 'Excellent']
            predicted_category = categories[prediction]
            confidence = max(probability) * 100
            
            result = {
                'predicted_category': predicted_category,
                'confidence': confidence,
                'probabilities': {
                    cat: prob * 100 
                    for cat, prob in zip(categories, probability)
                }
            }
            
            return result
    ```

    ---

    ## 6. Development Workflow

    ### 6.1 Git Workflow

    ```bash
    # Create feature branch
    git checkout -b feature/new-feature

    # Make changes
    # ... edit files ...

    # Stage changes
    git add .

    # Commit with meaningful message
    git commit -m "Add: New feature description"

    # Push to remote
    git push origin feature/new-feature

    # Create pull request
    # ... on GitHub/GitLab ...
    ```

    ### 6.2 Commit Message Guidelines

    **Format:**
    ```
    Type: Brief description

    Detailed explanation (if needed)

    - Related changes
    - Issue references
    ```

    **Types:**
    - `Add:` New features
    - `Fix:` Bug fixes
    - `Update:` Updates to existing features
    - `Refactor:` Code refactoring
    - `Docs:` Documentation changes
    - `Test:` Test additions/modifications

    **Examples:**

    ```
    Add: Random Forest model implementation

    - Implemented RandomForestModel class
    - Added hyperparameter tuning
    - Closes #123
    ```

    ```
    Fix: Data validation error handling

    Fixed issue where invalid dates caused crashes.
    Now properly validates and provides error messages.
    ```

    ### 6.3 Development Cycle

    1. **Plan**: Understand requirement
    2. **Design**: Plan implementation
    3. **Implement**: Write code
    4. **Test**: Write and run tests
    5. **Document**: Update documentation
    6. **Review**: Code review
    7. **Deploy**: Merge and deploy

    ---

    ## 7. Code Standards

    ### 7.1 Python Style Guide

    Follow **PEP 8** standards:

    ```python
    # Good
    def calculate_average_grade(grades):
        """Calculate average grade from list."""
        return sum(grades) / len(grades)

    # Bad
    def calcAvg(g):
        return sum(g)/len(g)
    ```

    ### 7.2 Naming Conventions

    ```python
    # Classes: PascalCase
    class StudentModel:
        pass

    # Functions/Methods: snake_case
    def train_model():
        pass

    # Constants: UPPER_SNAKE_CASE
    MAX_STUDENTS = 1000

    # Variables: snake_case
    student_count = 0

    # Private: Leading underscore
    def _internal_function():
        pass
    ```

    ### 7.3 Documentation Standards

    **Module Docstring:**
    ```python
    """
    Module Name: data_cleaner.py

    Description:
    This module provides functions for cleaning and preprocessing
    student performance data.

    Functions:
    - clean_data(): Clean raw data
    - handle_missing_values(): Handle missing values
    - remove_outliers(): Remove statistical outliers

    Author: Development Team
    Date: November 2025
    """
    ```

    **Function Docstring:**
    ```python
    def train_model(X_train, y_train, model_type='random_forest'):
        """
        Train machine learning model
        
        This function trains a specified ML model using the provided
        training data.
        
        Args:
            X_train (pd.DataFrame): Training features
            y_train (pd.Series): Training labels
            model_type (str): Type of model ('random_forest', 'xgboost', etc.)
        
        Returns:
            tuple: (trained_model, training_metrics)
                - trained_model: Trained model object
                - training_metrics (dict): Dictionary of training metrics
        
        Raises:
            ValueError: If model_type is not supported
            Exception: If training fails
        
        Example:
            >>> X_train = df[features]
            >>> y_train = df['target']
            >>> model, metrics = train_model(X_train, y_train, 'random_forest')
            >>> print(f"Accuracy: {metrics['accuracy']:.2f}")
        
        Note:
            Model parameters are loaded from config.ModelConfig
        """
        pass
    ```

    ### 7.4 Code Organization

    ```python
    # 1. Imports
    import pandas as pd
    import numpy as np
    from sklearn.model_selection import train_test_split

    # 2. Constants
    DEFAULT_TEST_SIZE = 0.2
    RANDOM_STATE = 42

    # 3. Classes
    class DataProcessor:
        pass

    # 4. Functions
    def load_data(filepath):
        pass

    # 5. Main execution
    if __name__ == "__main__":
        main()
    ```

    ---

    ## 8. Testing

    ### 8.1 Writing Tests

    **File:** `tests/test_data_processing.py`

    ```python
    import pytest
    import pandas as pd
    from src.data_processing.data_cleaner import clean_data

    class TestDataCleaning:
        """Test data cleaning functions"""
        
        @pytest.fixture
        def sample_data(self):
            """Create sample data for testing"""
            return pd.DataFrame({
                'student_id': ['S001', 'S002', 'S003'],
                'age': [15, 16, None],
                'grade': [85, 90, 78]
            })
        
        def test_clean_data_removes_nulls(self, sample_data):
            """Test that clean_data removes null values"""
            result = clean_data(sample_data)
            assert result.isnull().sum().sum() == 0
        
        def test_clean_data_maintains_shape(self, sample_data):
            """Test that cleaning maintains data shape"""
            result = clean_data(sample_data)
            assert len(result.columns) == len(sample_data.columns)
    ```

    ### 8.2 Running Tests

    ```bash
    # Run all tests
    pytest

    # Run specific test file
    pytest tests/test_data_processing.py

    # Run with coverage
    pytest --cov=src tests/

    # Run with verbose output
    pytest -v

    # Run specific test
    pytest tests/test_data_processing.py::TestDataCleaning::test_clean_data
    ```

    ### 8.3 Test Coverage

    Aim for >80% code coverage:

    ```bash
    # Generate coverage report
    pytest --cov=src --cov-report=html tests/

    # View report
    open htmlcov/index.html
    ```

    ---

    ## 9. API Reference

    ### 9.1 REST API Endpoints

    **Base URL:** `http://localhost:5000/api/v1`

    #### Upload Data
    ```
    POST /api/v1/data/upload
    Content-Type: multipart/form-data

    Parameters:
    - file: CSV file (required)

    Response:
    {
        "success": true,
        "message": "Data uploaded successfully",
        "records_count": 150
    }
    ```

    #### Make Prediction
    ```
    POST /api/v1/predict
    Content-Type: application/json

    Body:
    {
        "student_id": "STU001",
        "age": 16,
        "attendance_rate": 85.5,
        ... (other features)
    }

    Response:
    {
        "success": true,
        "prediction": {
            "category": "Excellent",
            "confidence": 87.5,
            "probabilities": {
                "At Risk": 5.2,
                "Average": 7.3,
                "Excellent": 87.5
            }
        }
    }
    ```

    #### Get Student History
    ```
    GET /api/v1/student/{student_id}/history

    Response:
    {
        "student_id": "STU001",
        "predictions": [
            {
                "date": "2025-11-20",
                "predicted_category": "Excellent",
                "actual_grade": 85
            }
        ]
    }
    ```

    ### 9.2 Python API

    ```python
    # Example: Using the predictor module
    from src.prediction.predictor import StudentPerformancePredictor

    # Initialize predictor
    predictor = StudentPerformancePredictor('models/random_forest_model.pkl')

    # Prepare student data
    student_data = {
        'age': 16,
        'attendance_rate': 85.5,
        'study_hours_per_week': 10,
        # ... other features
    }

    # Make prediction
    result = predictor.predict_performance(student_data)

    print(f"Predicted Category: {result['predicted_category']}")
    print(f"Confidence: {result['confidence']:.2f}%")
    ```

    ---

    ## 10. Database Schema

    ### 10.1 Tables

    #### Students Table
    ```sql
    CREATE TABLE students (
        id INT PRIMARY KEY AUTO_INCREMENT,
        student_id VARCHAR(50) UNIQUE NOT NULL,
        gender VARCHAR(20),
        age INT,
        attendance_rate DECIMAL(5,2),
        study_hours_per_week DECIMAL(5,2),
        previous_grade DECIMAL(5,2),
        assignment_score DECIMAL(5,2),
        test_score DECIMAL(5,2),
        parental_education VARCHAR(50),
        parental_support VARCHAR(20),
        extracurricular_activities VARCHAR(10),
        internet_access VARCHAR(10),
        final_grade DECIMAL(5,2),
        performance_category VARCHAR(20),
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
        INDEX idx_student_id (student_id),
        INDEX idx_created_at (created_at)
    );
    ```

    #### Predictions Table
    ```sql
    CREATE TABLE predictions (
        id INT PRIMARY KEY AUTO_INCREMENT,
        student_id VARCHAR(50),
        model_name VARCHAR(50),
        predicted_grade DECIMAL(5,2),
        predicted_category VARCHAR(20),
        confidence_score DECIMAL(5,2),
        actual_grade DECIMAL(5,2),
        is_correct BOOLEAN,
        prediction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        features_json TEXT,
        INDEX idx_student_id (student_id),
        INDEX idx_prediction_date (prediction_date)
    );
    ```

    #### Model Metrics Table
    ```sql
    CREATE TABLE model_metrics (
        id INT PRIMARY KEY AUTO_INCREMENT,
        model_name VARCHAR(50),
        model_version VARCHAR(20),
        accuracy DECIMAL(5,4),
        precision DECIMAL(5,4),
        recall DECIMAL(5,4),
        f1_score DECIMAL(5,4),
        training_samples INT,
        test_samples INT,
        training_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        parameters_json TEXT,
        INDEX idx_model_name (model_name),
        INDEX idx_training_date (training_date)
    );
    ```

    ### 10.2 Database Operations

    ```python
    from config.database_config import DatabaseOperations

    # Context manager usage
    with DatabaseOperations() as db_ops:
        # Insert student
        student_data = {
            'student_id': 'STU001',
            'age': 16,
            'final_grade': 85
        }
        db_ops.insert_student(student_data)
        
        # Get student
        student = db_ops.get_student('STU001')
        
        # Update student
        db_ops.update_student('STU001', {'final_grade': 90})
        
        # Delete student
        db_ops.delete_student('STU001')
    ```

    ---

    ## 11. Deployment

    ### 11.1 Production Checklist

    - [ ] Update `.env` with production settings
    - [ ] Set `DEBUG=False`
    - [ ] Use strong `SECRET_KEY`
    - [ ] Configure production database
    - [ ] Enable HTTPS
    - [ ] Set up logging
    - [ ] Configure backups
    - [ ] Test all features
    - [ ] Document deployment process

    ### 11.2 Docker Deployment

    **Dockerfile:**
    ```dockerfile
    FROM python:3.8-slim

    WORKDIR /app

    COPY requirements.txt .
    RUN pip install --no-cache-dir -r requirements.txt

    COPY . .

    EXPOSE 5000

    CMD ["python", "web_app/app.py"]
    ```

    **Docker Compose:**
    ```yaml
    version: '3.8'

    services:
    web:
        build: .
        ports:
        - "5000:5000"
        environment:
        - DB_HOST=db
        - DB_USER=root
        - DB_PASSWORD=secret
        depends_on:
        - db
    
    db:
        image: mysql:8.0
        environment:
        - MYSQL_ROOT_PASSWORD=secret
        - MYSQL_DATABASE=student_performance_db
        volumes:
        - mysql_data:/var/lib/mysql

    volumes:
    mysql_data:
    ```

    **Deploy:**
    ```bash
    docker-compose up -d
    ```

    ---

    ## 12. Contributing

    ### 12.1 How to Contribute

    1. Fork the repository
    2. Create feature branch
    3. Make changes
    4. Write tests
    5. Update documentation
    6. Submit pull request

    ### 12.2 Pull Request Guidelines

    - Clear description of changes
    - Tests included
    - Documentation updated
    - Code follows style guide
    - All tests passing

    ---

    **End of Developer Guide**

    *For user information, see the [User Guide](USER_GUIDE.md)*

