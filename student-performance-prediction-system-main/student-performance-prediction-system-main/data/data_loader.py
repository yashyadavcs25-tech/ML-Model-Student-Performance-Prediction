"""
Data Loader Module

This module provides functions for loading data from various sources:
- CSV files
- Excel files
- MySQL database
- Kaggle datasets


"""

import pandas as pd
import os
from typing import Optional, Union
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DataLoader:
    """
    Data loader class for handling different data sources
    
    Supports:
    - CSV files
    - Excel files (.xlsx, .xls)
    - MySQL database
    - Kaggle datasets
    """
    
    def __init__(self):
        """Initialize DataLoader"""
        self.data = None
        logger.info("DataLoader initialized")
    
    def load_csv(self, filepath: str, **kwargs) -> pd.DataFrame:
        """
        Load data from CSV file
        
        Args:
            filepath (str): Path to CSV file
            **kwargs: Additional arguments for pd.read_csv()
        
        Returns:
            pd.DataFrame: Loaded data
        
        Example:
            >>> loader = DataLoader()
            >>> df = loader.load_csv('data/raw/students.csv')
        """
        try:
            if not os.path.exists(filepath):
                raise FileNotFoundError(f"File not found: {filepath}")
            
            logger.info(f"Loading CSV from: {filepath}")
            self.data = pd.read_csv(filepath, **kwargs)
            logger.info(f"Loaded {len(self.data)} records from CSV")
            
            return self.data
            
        except Exception as e:
            logger.error(f"Error loading CSV: {str(e)}")
            raise
    
    def load_excel(self, filepath: str, sheet_name: Union[str, int] = 0, **kwargs) -> pd.DataFrame:
        """
        Load data from Excel file
        
        Args:
            filepath (str): Path to Excel file
            sheet_name: Sheet name or index (default: 0)
            **kwargs: Additional arguments for pd.read_excel()
        
        Returns:
            pd.DataFrame: Loaded data
        
        Example:
            >>> loader = DataLoader()
            >>> df = loader.load_excel('data/raw/students.xlsx', sheet_name='Sheet1')
        """
        try:
            if not os.path.exists(filepath):
                raise FileNotFoundError(f"File not found: {filepath}")
            
            logger.info(f"Loading Excel from: {filepath}")
            self.data = pd.read_excel(filepath, sheet_name=sheet_name, **kwargs)
            logger.info(f"Loaded {len(self.data)} records from Excel")
            
            return self.data
            
        except Exception as e:
            logger.error(f"Error loading Excel: {str(e)}")
            raise
    
    def load_from_database(self, query: str, connection_string: Optional[str] = None) -> pd.DataFrame:
        """
        Load data from MySQL database
        
        Args:
            query (str): SQL query to execute
            connection_string (str): Database connection string (optional)
        
        Returns:
            pd.DataFrame: Loaded data
        
        Example:
            >>> loader = DataLoader()
            >>> df = loader.load_from_database('SELECT * FROM students')
        """
        try:
            from sqlalchemy import create_engine
            from config.database_config import DatabaseConfig
            
            # Use provided connection string or default
            if connection_string is None:
                connection_string = DatabaseConfig.SQLALCHEMY_DATABASE_URI
            
            logger.info("Connecting to database...")
            engine = create_engine(connection_string)
            
            logger.info(f"Executing query: {query[:50]}...")
            self.data = pd.read_sql(query, engine)
            logger.info(f"Loaded {len(self.data)} records from database")
            
            return self.data
            
        except Exception as e:
            logger.error(f"Error loading from database: {str(e)}")
            raise
    
    def load_from_kaggle(self, dataset_name: str, filename: Optional[str] = None, 
                        download_path: str = 'data/external') -> pd.DataFrame:
        """
        Download and load data from Kaggle
        
        Args:
            dataset_name (str): Kaggle dataset name (e.g., 'username/dataset-name')
            filename (str): Specific file to load (optional)
            download_path (str): Where to download the dataset
        
        Returns:
            pd.DataFrame: Loaded data
        
        Example:
            >>> loader = DataLoader()
            >>> df = loader.load_from_kaggle('spscientist/students-performance-in-exams')
        
        Note:
            Requires Kaggle API credentials to be configured
        """
        try:
            import kaggle
            
            # Create download directory if it doesn't exist
            os.makedirs(download_path, exist_ok=True)
            
            logger.info(f"Downloading Kaggle dataset: {dataset_name}")
            kaggle.api.dataset_download_files(dataset_name, path=download_path, unzip=True)
            
            # If specific filename provided, load it
            if filename:
                filepath = os.path.join(download_path, filename)
            else:
                # Find first CSV file in download directory
                files = [f for f in os.listdir(download_path) if f.endswith('.csv')]
                if not files:
                    raise FileNotFoundError("No CSV files found in downloaded dataset")
                filepath = os.path.join(download_path, files[0])
            
            logger.info(f"Loading data from: {filepath}")
            self.data = pd.read_csv(filepath)
            logger.info(f"Loaded {len(self.data)} records from Kaggle dataset")
            
            return self.data
            
        except Exception as e:
            logger.error(f"Error loading from Kaggle: {str(e)}")
            raise
    
    def save_csv(self, filepath: str, data: Optional[pd.DataFrame] = None, **kwargs):
        """
        Save data to CSV file
        
        Args:
            filepath (str): Path to save CSV file
            data (pd.DataFrame): Data to save (uses self.data if None)
            **kwargs: Additional arguments for DataFrame.to_csv()
        
        Example:
            >>> loader = DataLoader()
            >>> loader.save_csv('data/processed/clean_students.csv')
        """
        try:
            data_to_save = data if data is not None else self.data
            
            if data_to_save is None:
                raise ValueError("No data to save")
            
            # Create directory if it doesn't exist
            os.makedirs(os.path.dirname(filepath), exist_ok=True)
            
            logger.info(f"Saving data to: {filepath}")
            data_to_save.to_csv(filepath, index=False, **kwargs)
            logger.info(f"Saved {len(data_to_save)} records to CSV")
            
        except Exception as e:
            logger.error(f"Error saving CSV: {str(e)}")
            raise
    
    def get_data_info(self) -> dict:
        """
        Get information about loaded data
        
        Returns:
            dict: Data information (shape, columns, memory usage, etc.)
        
        Example:
            >>> loader = DataLoader()
            >>> loader.load_csv('data/raw/students.csv')
            >>> info = loader.get_data_info()
            >>> print(info)
        """
        if self.data is None:
            return {"error": "No data loaded"}
        
        info = {
            "shape": self.data.shape,
            "rows": len(self.data),
            "columns": len(self.data.columns),
            "column_names": list(self.data.columns),
            "dtypes": dict(self.data.dtypes),
            "memory_usage_mb": self.data.memory_usage(deep=True).sum() / 1024**2,
            "missing_values": dict(self.data.isnull().sum()),
            "duplicates": self.data.duplicated().sum()
        }
        
        return info


# Convenience functions

def load_csv(filepath: str, **kwargs) -> pd.DataFrame:
    """Quick function to load CSV"""
    loader = DataLoader()
    return loader.load_csv(filepath, **kwargs)


def load_excel(filepath: str, **kwargs) -> pd.DataFrame:
    """Quick function to load Excel"""
    loader = DataLoader()
    return loader.load_excel(filepath, **kwargs)


def load_from_database(query: str, connection_string: Optional[str] = None) -> pd.DataFrame:
    """Quick function to load from database"""
    loader = DataLoader()
    return loader.load_from_database(query, connection_string)


if __name__ == "__main__":
    # Example usage
    print("DataLoader Module")
    print("=" * 50)
    
    # Example 1: Load CSV
    try:
        loader = DataLoader()
        df = loader.load_csv('data/raw/sample_data_template.csv')
        print("\n✓ Loaded CSV successfully")
        print(f"  Shape: {df.shape}")
        print(f"  Columns: {list(df.columns)}")
    except Exception as e:
        print(f"\n✗ Error loading CSV: {e}")
    
    # Show info
    print("\nDataLoader ready to use!")
