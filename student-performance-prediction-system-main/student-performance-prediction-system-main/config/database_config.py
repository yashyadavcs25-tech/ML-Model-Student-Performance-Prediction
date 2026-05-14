"""
Database Configuration and Connection Module

This module handles all database connections and operations for the
Student Performance Prediction System.

Features:
- MySQL connection management
- Table creation and schema management
- CRUD operations
- Connection pooling
- Error handling

"""

import os
import pymysql
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Text, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, scoped_session
from sqlalchemy.pool import QueuePool
from datetime import datetime
import logging

# Import configuration
from config.config import DatabaseConfig, log_config

# Setup logging
logging.basicConfig(
    level=log_config.LOG_LEVEL,
    format=log_config.LOG_FORMAT,
    datefmt=log_config.DATE_FORMAT
)
logger = logging.getLogger(__name__)

# SQLAlchemy Base
Base = declarative_base()


# ============================================================================
# DATABASE MODELS (Tables)
# ============================================================================

class Student(Base):
    """Student table model"""
    
    __tablename__ = 'students'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    student_id = Column(String(50), unique=True, nullable=False, index=True)
    gender = Column(String(20))
    age = Column(Integer)
    attendance_rate = Column(Float)
    study_hours_per_week = Column(Float)
    previous_grade = Column(Float)
    assignment_score = Column(Float)
    test_score = Column(Float)
    parental_education = Column(String(50))
    parental_support = Column(String(20))
    extracurricular_activities = Column(String(10))
    internet_access = Column(String(10))
    final_grade = Column(Float)
    performance_category = Column(String(20))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<Student(student_id='{self.student_id}', grade={self.final_grade})>"


class Prediction(Base):
    """Prediction history table model"""
    
    __tablename__ = 'predictions'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    student_id = Column(String(50), index=True)
    model_name = Column(String(50))
    predicted_grade = Column(Float)
    predicted_category = Column(String(20))
    confidence_score = Column(Float)
    actual_grade = Column(Float, nullable=True)
    is_correct = Column(Boolean, nullable=True)
    prediction_date = Column(DateTime, default=datetime.utcnow)
    features_json = Column(Text)  # JSON string of input features
    
    def __repr__(self):
        return f"<Prediction(student_id='{self.student_id}', predicted={self.predicted_category})>"


class ModelMetrics(Base):
    """Model training metrics table"""
    
    __tablename__ = 'model_metrics'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    model_name = Column(String(50))
    model_version = Column(String(20))
    accuracy = Column(Float)
    precision = Column(Float)
    recall = Column(Float)
    f1_score = Column(Float)
    training_samples = Column(Integer)
    test_samples = Column(Integer)
    training_date = Column(DateTime, default=datetime.utcnow)
    parameters_json = Column(Text)  # JSON string of model parameters
    
    def __repr__(self):
        return f"<ModelMetrics(model='{self.model_name}', accuracy={self.accuracy})>"


class DataUpload(Base):
    """Data upload history table"""
    
    __tablename__ = 'data_uploads'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    filename = Column(String(255))
    file_size = Column(Integer)  # in bytes
    rows_count = Column(Integer)
    upload_date = Column(DateTime, default=datetime.utcnow)
    upload_status = Column(String(20))  # success, failed, processing
    error_message = Column(Text, nullable=True)
    uploaded_by = Column(String(100), default='system')
    
    def __repr__(self):
        return f"<DataUpload(filename='{self.filename}', status='{self.upload_status}')>"


# ============================================================================
# DATABASE CONNECTION CLASS
# ============================================================================

class DatabaseConnection:
    """
    Database connection manager
    
    This class handles all database connections and operations.
    It implements the singleton pattern to ensure only one connection pool exists.
    """
    
    _instance = None
    _engine = None
    _session_factory = None
    
    def __new__(cls):
        """Implement singleton pattern"""
        if cls._instance is None:
            cls._instance = super(DatabaseConnection, cls).__new__(cls)
        return cls._instance
    
    def __init__(self):
        """Initialize database connection"""
        if self._engine is None:
            self._initialize_engine()
    
    def _initialize_engine(self):
        """Initialize SQLAlchemy engine"""
        try:
            # Create engine with connection pooling
            self._engine = create_engine(
                DatabaseConfig.SQLALCHEMY_DATABASE_URI,
                poolclass=QueuePool,
                pool_size=DatabaseConfig.SQLALCHEMY_POOL_SIZE,
                max_overflow=DatabaseConfig.SQLALCHEMY_MAX_OVERFLOW,
                pool_pre_ping=True,  # Verify connections before using
                echo=False  # Set to True for SQL query logging
            )
            
            # Create session factory
            self._session_factory = scoped_session(
                sessionmaker(bind=self._engine)
            )
            
            logger.info("Database engine initialized successfully")
            
        except Exception as e:
            logger.error(f"Failed to initialize database engine: {str(e)}")
            raise
    
    @property
    def engine(self):
        """Get database engine"""
        if self._engine is None:
            self._initialize_engine()
        return self._engine
    
    def get_session(self):
        """
        Get database session
        
        Returns:
            Session: SQLAlchemy session object
        """
        if self._session_factory is None:
            self._initialize_engine()
        return self._session_factory()
    
    def close_session(self):
        """Close all sessions"""
        if self._session_factory:
            self._session_factory.remove()
    
    def create_tables(self):
        """
        Create all database tables
        
        This method creates all tables defined in the models.
        """
        try:
            Base.metadata.create_all(self.engine)
            logger.info("All database tables created successfully")
            return True
        except Exception as e:
            logger.error(f"Failed to create tables: {str(e)}")
            return False
    
    def drop_tables(self):
        """
        Drop all database tables
        
        WARNING: This will delete all data!
        """
        try:
            Base.metadata.drop_all(self.engine)
            logger.warning("All database tables dropped")
            return True
        except Exception as e:
            logger.error(f"Failed to drop tables: {str(e)}")
            return False
    
    def test_connection(self):
        """
        Test database connection
        
        Returns:
            bool: True if connection successful, False otherwise
        """
        try:
            with self.engine.connect() as connection:
                connection.execute("SELECT 1")
            logger.info("Database connection test successful")
            return True
        except Exception as e:
            logger.error(f"Database connection test failed: {str(e)}")
            return False


# ============================================================================
# DATABASE OPERATIONS
# ============================================================================

class DatabaseOperations:
    """
    Database operations class
    
    This class provides methods for common database operations.
    """
    
    def __init__(self):
        """Initialize database operations"""
        self.db = DatabaseConnection()
        self.session = self.db.get_session()
    
    def __enter__(self):
        """Context manager entry"""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        if exc_type is not None:
            self.session.rollback()
        self.session.close()
    
    # Student Operations
    
    def insert_student(self, student_data):
        """
        Insert new student record
        
        Args:
            student_data (dict): Student data dictionary
        
        Returns:
            Student: Created student object or None if failed
        """
        try:
            student = Student(**student_data)
            self.session.add(student)
            self.session.commit()
            logger.info(f"Student {student_data.get('student_id')} inserted successfully")
            return student
        except Exception as e:
            self.session.rollback()
            logger.error(f"Failed to insert student: {str(e)}")
            return None
    
    def get_student(self, student_id):
        """Get student by ID"""
        try:
            return self.session.query(Student).filter_by(student_id=student_id).first()
        except Exception as e:
            logger.error(f"Failed to get student: {str(e)}")
            return None
    
    def update_student(self, student_id, update_data):
        """Update student record"""
        try:
            student = self.get_student(student_id)
            if student:
                for key, value in update_data.items():
                    setattr(student, key, value)
                student.updated_at = datetime.utcnow()
                self.session.commit()
                logger.info(f"Student {student_id} updated successfully")
                return True
            return False
        except Exception as e:
            self.session.rollback()
            logger.error(f"Failed to update student: {str(e)}")
            return False
    
    def delete_student(self, student_id):
        """Delete student record"""
        try:
            student = self.get_student(student_id)
            if student:
                self.session.delete(student)
                self.session.commit()
                logger.info(f"Student {student_id} deleted successfully")
                return True
            return False
        except Exception as e:
            self.session.rollback()
            logger.error(f"Failed to delete student: {str(e)}")
            return False
    
    def get_all_students(self, limit=None):
        """Get all students"""
        try:
            query = self.session.query(Student)
            if limit:
                query = query.limit(limit)
            return query.all()
        except Exception as e:
            logger.error(f"Failed to get students: {str(e)}")
            return []
    
    # Prediction Operations
    
    def insert_prediction(self, prediction_data):
        """Insert new prediction record"""
        try:
            prediction = Prediction(**prediction_data)
            self.session.add(prediction)
            self.session.commit()
            logger.info("Prediction inserted successfully")
            return prediction
        except Exception as e:
            self.session.rollback()
            logger.error(f"Failed to insert prediction: {str(e)}")
            return None
    
    def get_predictions(self, student_id=None, limit=100):
        """Get predictions"""
        try:
            query = self.session.query(Prediction)
            if student_id:
                query = query.filter_by(student_id=student_id)
            return query.order_by(Prediction.prediction_date.desc()).limit(limit).all()
        except Exception as e:
            logger.error(f"Failed to get predictions: {str(e)}")
            return []
    
    # Model Metrics Operations
    
    def insert_model_metrics(self, metrics_data):
        """Insert model metrics"""
        try:
            metrics = ModelMetrics(**metrics_data)
            self.session.add(metrics)
            self.session.commit()
            logger.info(f"Model metrics for {metrics_data.get('model_name')} inserted")
            return metrics
        except Exception as e:
            self.session.rollback()
            logger.error(f"Failed to insert model metrics: {str(e)}")
            return None
    
    def get_latest_model_metrics(self, model_name):
        """Get latest metrics for a model"""
        try:
            return self.session.query(ModelMetrics)\
                .filter_by(model_name=model_name)\
                .order_by(ModelMetrics.training_date.desc())\
                .first()
        except Exception as e:
            logger.error(f"Failed to get model metrics: {str(e)}")
            return None
    
    # Data Upload Operations
    
    def insert_upload_record(self, upload_data):
        """Insert data upload record"""
        try:
            upload = DataUpload(**upload_data)
            self.session.add(upload)
            self.session.commit()
            logger.info(f"Upload record for {upload_data.get('filename')} inserted")
            return upload
        except Exception as e:
            self.session.rollback()
            logger.error(f"Failed to insert upload record: {str(e)}")
            return None


# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

def initialize_database():
    """
    Initialize database (create tables if they don't exist)
    
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        db = DatabaseConnection()
        if db.test_connection():
            db.create_tables()
            logger.info("Database initialized successfully")
            return True
        return False
    except Exception as e:
        logger.error(f"Failed to initialize database: {str(e)}")
        return False


def check_database_health():
    """
    Check database health
    
    Returns:
        dict: Database health status
    """
    health_status = {
        'connection': False,
        'tables_exist': False,
        'can_query': False
    }
    
    try:
        db = DatabaseConnection()
        
        # Test connection
        health_status['connection'] = db.test_connection()
        
        # Check if tables exist
        if health_status['connection']:
            with db.get_session() as session:
                try:
                    # Try to query a table
                    session.query(Student).first()
                    health_status['tables_exist'] = True
                    health_status['can_query'] = True
                except Exception:
                    health_status['tables_exist'] = False
        
    except Exception as e:
        logger.error(f"Health check failed: {str(e)}")
    
    return health_status


# ============================================================================
# MODULE INITIALIZATION
# ============================================================================

if __name__ == "__main__":
    print("Database Configuration Module")
    print("=" * 50)
    
    # Test connection
    db = DatabaseConnection()
    if db.test_connection():
        print("✓ Database connection successful")
        
        # Create tables
        if db.create_tables():
            print("✓ Database tables created")
        
        # Health check
        health = check_database_health()
        print(f"\nHealth Status:")
        for key, value in health.items():
            status = "✓" if value else "✗"
            print(f"  {status} {key}: {value}")
    else:
        print("✗ Database connection failed")
