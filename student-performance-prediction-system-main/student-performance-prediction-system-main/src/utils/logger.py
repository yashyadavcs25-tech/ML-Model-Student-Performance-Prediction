"""
Logging Utility Module

This module provides logging configuration and utilities for the
Student Performance Prediction System.

Features:
- Colored console logging
- File logging with rotation
- Multiple log levels
- Structured logging
- Performance logging

"""

import logging
import logging.handlers
import os
import sys
from datetime import datetime
from pathlib import Path

# Import configuration
try:
    from config.config import log_config, LOGS_DIR
except ImportError:
    LOGS_DIR = 'logs'
    os.makedirs(LOGS_DIR, exist_ok=True)
    
    class log_config:
        APP_LOG_FILE = os.path.join(LOGS_DIR, 'application.log')
        ERROR_LOG_FILE = os.path.join(LOGS_DIR, 'errors.log')
        MODEL_LOG_FILE = os.path.join(LOGS_DIR, 'model_training.log')
        LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        DATE_FORMAT = '%Y-%m-%d %H:%M:%S'
        LOG_LEVEL = 'INFO'
        MAX_LOG_SIZE = 10 * 1024 * 1024
        BACKUP_COUNT = 5


# ============================================================================
# COLOR FORMATTING
# ============================================================================

class ColoredFormatter(logging.Formatter):
    """
    Colored log formatter for console output
    """
    
    # Color codes
    COLORS = {
        'DEBUG': '\033[36m',     # Cyan
        'INFO': '\033[32m',      # Green
        'WARNING': '\033[33m',   # Yellow
        'ERROR': '\033[31m',     # Red
        'CRITICAL': '\033[35m',  # Magenta
        'RESET': '\033[0m'       # Reset
    }
    
    def format(self, record):
        """Format log record with colors"""
        # Add color to levelname
        levelname = record.levelname
        if levelname in self.COLORS:
            colored_levelname = (
                f"{self.COLORS[levelname]}{levelname}{self.COLORS['RESET']}"
            )
            record.levelname = colored_levelname
        
        # Format the message
        formatted = super().format(record)
        
        return formatted


# ============================================================================
# LOGGER SETUP
# ============================================================================

def setup_logger(
    name='app',
    log_level=None,
    log_file=None,
    console_output=True,
    file_output=True
):
    """
    Setup and configure logger
    
    Args:
        name (str): Logger name
        log_level (str): Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        log_file (str): Path to log file
        console_output (bool): Enable console output
        file_output (bool): Enable file output
    
    Returns:
        logging.Logger: Configured logger object
    """
    
    # Create logger
    logger = logging.getLogger(name)
    
    # Set log level
    if log_level is None:
        log_level = log_config.LOG_LEVEL
    logger.setLevel(getattr(logging, log_level.upper()))
    
    # Remove existing handlers
    logger.handlers = []
    
    # Create formatters
    file_formatter = logging.Formatter(
        log_config.LOG_FORMAT,
        datefmt=log_config.DATE_FORMAT
    )
    
    console_formatter = ColoredFormatter(
        log_config.LOG_FORMAT,
        datefmt=log_config.DATE_FORMAT
    )
    
    # Console handler
    if console_output:
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.DEBUG)
        console_handler.setFormatter(console_formatter)
        logger.addHandler(console_handler)
    
    # File handler with rotation
    if file_output:
        if log_file is None:
            log_file = log_config.APP_LOG_FILE
        
        # Ensure log directory exists
        os.makedirs(os.path.dirname(log_file), exist_ok=True)
        
        file_handler = logging.handlers.RotatingFileHandler(
            log_file,
            maxBytes=log_config.MAX_LOG_SIZE,
            backupCount=log_config.BACKUP_COUNT
        )
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(file_formatter)
        logger.addHandler(file_handler)
    
    # Prevent propagation to root logger
    logger.propagate = False
    
    return logger


def get_logger(name='app'):
    """
    Get or create logger
    
    Args:
        name (str): Logger name
    
    Returns:
        logging.Logger: Logger object
    """
    return logging.getLogger(name) if logging.getLogger(name).handlers else setup_logger(name)


# ============================================================================
# SPECIALIZED LOGGERS
# ============================================================================

def get_model_logger():
    """Get logger for model training"""
    return setup_logger(
        name='model',
        log_file=log_config.MODEL_LOG_FILE
    )


def get_error_logger():
    """Get logger for errors"""
    logger = setup_logger(
        name='error',
        log_file=log_config.ERROR_LOG_FILE
    )
    logger.setLevel(logging.ERROR)
    return logger


# ============================================================================
# LOGGING DECORATORS
# ============================================================================

def log_execution_time(logger=None):
    """
    Decorator to log function execution time
    
    Args:
        logger: Logger object (optional)
    
    Usage:
        @log_execution_time()
        def my_function():
            pass
    """
    import time
    from functools import wraps
    
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            nonlocal logger
            if logger is None:
                logger = get_logger()
            
            start_time = time.time()
            logger.info(f"Starting execution: {func.__name__}")
            
            try:
                result = func(*args, **kwargs)
                end_time = time.time()
                execution_time = end_time - start_time
                logger.info(
                    f"Completed execution: {func.__name__} "
                    f"(Time: {execution_time:.2f}s)"
                )
                return result
            except Exception as e:
                end_time = time.time()
                execution_time = end_time - start_time
                logger.error(
                    f"Failed execution: {func.__name__} "
                    f"(Time: {execution_time:.2f}s) - Error: {str(e)}"
                )
                raise
        
        return wrapper
    return decorator


def log_function_call(logger=None):
    """
    Decorator to log function calls with arguments
    
    Args:
        logger: Logger object (optional)
    
    Usage:
        @log_function_call()
        def my_function(arg1, arg2):
            pass
    """
    from functools import wraps
    
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            nonlocal logger
            if logger is None:
                logger = get_logger()
            
            # Log function call
            args_str = ', '.join([repr(arg) for arg in args])
            kwargs_str = ', '.join([f"{k}={repr(v)}" for k, v in kwargs.items()])
            all_args = ', '.join(filter(None, [args_str, kwargs_str]))
            
            logger.debug(f"Calling {func.__name__}({all_args})")
            
            try:
                result = func(*args, **kwargs)
                logger.debug(f"{func.__name__} returned: {repr(result)}")
                return result
            except Exception as e:
                logger.error(f"{func.__name__} raised exception: {str(e)}")
                raise
        
        return wrapper
    return decorator


# ============================================================================
# CONTEXT MANAGERS
# ============================================================================

class LogContext:
    """
    Context manager for logging operations
    
    Usage:
        with LogContext('Data Processing'):
            # Your code here
            pass
    """
    
    def __init__(self, operation_name, logger=None):
        """
        Initialize log context
        
        Args:
            operation_name (str): Name of the operation
            logger: Logger object (optional)
        """
        self.operation_name = operation_name
        self.logger = logger if logger else get_logger()
        self.start_time = None
    
    def __enter__(self):
        """Enter context"""
        self.start_time = datetime.now()
        self.logger.info(f"Starting: {self.operation_name}")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Exit context"""
        end_time = datetime.now()
        duration = (end_time - self.start_time).total_seconds()
        
        if exc_type is None:
            self.logger.info(
                f"Completed: {self.operation_name} "
                f"(Duration: {duration:.2f}s)"
            )
        else:
            self.logger.error(
                f"Failed: {self.operation_name} "
                f"(Duration: {duration:.2f}s) - "
                f"Error: {exc_val}"
            )
        
        return False  # Don't suppress exceptions


# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

def log_dataframe_info(df, logger=None, name="DataFrame"):
    """
    Log pandas DataFrame information
    
    Args:
        df: pandas DataFrame
        logger: Logger object (optional)
        name (str): Name to identify the DataFrame
    """
    if logger is None:
        logger = get_logger()
    
    logger.info(f"{name} Info:")
    logger.info(f"  Shape: {df.shape}")
    logger.info(f"  Columns: {list(df.columns)}")
    logger.info(f"  Memory Usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
    logger.info(f"  Missing Values: {df.isnull().sum().sum()}")


def log_model_metrics(metrics, logger=None, model_name="Model"):
    """
    Log model performance metrics
    
    Args:
        metrics (dict): Dictionary of metrics
        logger: Logger object (optional)
        model_name (str): Name of the model
    """
    if logger is None:
        logger = get_model_logger()
    
    logger.info(f"{model_name} Performance Metrics:")
    for metric_name, metric_value in metrics.items():
        if isinstance(metric_value, float):
            logger.info(f"  {metric_name}: {metric_value:.4f}")
        else:
            logger.info(f"  {metric_name}: {metric_value}")


def log_system_info(logger=None):
    """
    Log system information
    
    Args:
        logger: Logger object (optional)
    """
    import platform
    
    if logger is None:
        logger = get_logger()
    
    logger.info("System Information:")
    logger.info(f"  Python Version: {sys.version}")
    logger.info(f"  Platform: {platform.platform()}")
    logger.info(f"  Machine: {platform.machine()}")
    logger.info(f"  Processor: {platform.processor()}")


# ============================================================================
# MODULE INITIALIZATION
# ============================================================================

# Create default logger
default_logger = setup_logger('app')


if __name__ == "__main__":
    # Test logging
    logger = get_logger('test')
    
    logger.debug("This is a debug message")
    logger.info("This is an info message")
    logger.warning("This is a warning message")
    logger.error("This is an error message")
    logger.critical("This is a critical message")
    
    print("\n" + "="*50)
    print("Logger module test completed successfully!")
    print(f"Log files created in: {LOGS_DIR}")
