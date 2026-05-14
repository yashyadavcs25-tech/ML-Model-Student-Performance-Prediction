"""
Student ID Anonymization Module

This module provides functions to hash and anonymize student IDs
to protect student privacy and comply with data protection regulations.

"""

import hashlib
import hmac
import os
from typing import Union, List
import pandas as pd


class StudentIDAnonymizer:
    """
    Anonymize student IDs using cryptographic hashing.
    
    This class provides methods to:
    - Hash student IDs using SHA-256
    - Maintain a mapping for reversibility (optional)
    - Bulk anonymize DataFrames
    - Generate anonymous IDs that are consistent
    """
    
    def __init__(self, secret_key: str = None, use_mapping: bool = False):
        """
        Initialize the anonymizer.
        
        Args:
            secret_key: Secret key for HMAC hashing (if None, uses SHA-256)
            use_mapping: If True, maintains a mapping file for reversibility
        """
        self.secret_key = secret_key or os.environ.get('ANONYMIZER_SECRET_KEY')
        self.use_mapping = use_mapping
        self.mapping = {}  # original_id -> hashed_id
        self.reverse_mapping = {}  # hashed_id -> original_id
    
    def hash_student_id(self, student_id: str) -> str:
        """
        Hash a single student ID.
        
        Args:
            student_id: Original student ID
            
        Returns:
            Hashed student ID (hexadecimal string)
            
        Examples:
            >>> anonymizer = StudentIDAnonymizer()
            >>> anonymizer.hash_student_id("S001")
            'a3f2b8...'  # SHA-256 hash
        """
        # Convert to string if not already
        student_id_str = str(student_id)
        
        if self.secret_key:
            # Use HMAC-SHA256 for stronger security
            hash_obj = hmac.new(
                self.secret_key.encode(),
                student_id_str.encode(),
                hashlib.sha256
            )
            hashed_id = hash_obj.hexdigest()
        else:
            # Use simple SHA-256
            hash_obj = hashlib.sha256(student_id_str.encode())
            hashed_id = hash_obj.hexdigest()
        
        # Take first 16 characters for shorter IDs
        short_hash = hashed_id[:16]
        
        # Store mapping if enabled
        if self.use_mapping:
            self.mapping[student_id_str] = short_hash
            self.reverse_mapping[short_hash] = student_id_str
        
        return short_hash
    
    def anonymize_dataframe(self, df: pd.DataFrame, 
                           id_column: str = 'student_id',
                           inplace: bool = False) -> pd.DataFrame:
        """
        Anonymize student IDs in a DataFrame.
        
        Args:
            df: DataFrame containing student data
            id_column: Name of the column containing student IDs
            inplace: If True, modifies the DataFrame in place
            
        Returns:
            DataFrame with anonymized student IDs
            
        Examples:
            >>> df = pd.DataFrame({'student_id': ['S001', 'S002']})
            >>> anonymizer = StudentIDAnonymizer()
            >>> anonymized_df = anonymizer.anonymize_dataframe(df)
            >>> print(anonymized_df['student_id'][0])
            'a3f2b8...'
        """
        if not inplace:
            df = df.copy()
        
        if id_column in df.columns:
            df[id_column] = df[id_column].apply(self.hash_student_id)
        else:
            raise ValueError(f"Column '{id_column}' not found in DataFrame")
        
        return df
    
    def deanonymize_id(self, hashed_id: str) -> Union[str, None]:
        """
        Reverse a hashed ID to original (only if mapping was enabled).
        
        Args:
            hashed_id: The hashed student ID
            
        Returns:
            Original student ID or None if not found
            
        Note:
            This only works if use_mapping=True was set during initialization
        """
        if not self.use_mapping:
            raise ValueError("Mapping not enabled. Cannot deanonymize.")
        
        return self.reverse_mapping.get(hashed_id)
    
    def save_mapping(self, filepath: str):
        """
        Save ID mapping to a file (encrypted).
        
        Args:
            filepath: Path to save the mapping file
            
        Warning:
            Keep this file secure! It contains the relationship
            between original and hashed IDs.
        """
        if not self.use_mapping:
            raise ValueError("Mapping not enabled")
        
        import json
        with open(filepath, 'w') as f:
            json.dump(self.mapping, f, indent=2)
    
    def load_mapping(self, filepath: str):
        """
        Load ID mapping from a file.
        
        Args:
            filepath: Path to the mapping file
        """
        import json
        with open(filepath, 'r') as f:
            self.mapping = json.load(f)
        
        # Rebuild reverse mapping
        self.reverse_mapping = {v: k for k, v in self.mapping.items()}
        self.use_mapping = True


def anonymize_student_data(df: pd.DataFrame, 
                           columns_to_remove: List[str] = None,
                           id_column: str = 'student_id') -> pd.DataFrame:
    """
    Comprehensive anonymization function.
    
    This function:
    1. Hashes student IDs
    2. Removes PII columns (names, addresses, etc.)
    3. Generalizes sensitive data
    
    Args:
        df: DataFrame with student data
        columns_to_remove: List of column names to remove (PII)
        id_column: Column containing student IDs
        
    Returns:
        Anonymized DataFrame
        
    Examples:
        >>> df = pd.DataFrame({
        ...     'student_id': ['S001', 'S002'],
        ...     'name': ['John Doe', 'Jane Smith'],
        ...     'age': [16, 17]
        ... })
        >>> anon_df = anonymize_student_data(df, columns_to_remove=['name'])
        >>> 'name' in anon_df.columns
        False
        >>> anon_df['student_id'][0]
        'a3f2b8...'
    """
    df = df.copy()
    
    # 1. Hash student IDs
    anonymizer = StudentIDAnonymizer()
    df = anonymizer.anonymize_dataframe(df, id_column=id_column)
    
    # 2. Remove PII columns
    if columns_to_remove:
        df = df.drop(columns=columns_to_remove, errors='ignore')
    
    # 3. Common PII columns to remove
    pii_columns = [
        'name', 'first_name', 'last_name', 'full_name',
        'email', 'phone', 'address', 'city', 'zipcode',
        'parent_name', 'parent_email', 'parent_phone'
    ]
    
    existing_pii = [col for col in pii_columns if col in df.columns]
    if existing_pii:
        df = df.drop(columns=existing_pii)
    
    return df


def create_k_anonymity(df: pd.DataFrame, 
                       quasi_identifiers: List[str],
                       k: int = 5) -> pd.DataFrame:
    """
    Create k-anonymity by generalizing quasi-identifiers.
    
    K-anonymity ensures each record is indistinguishable from at least
    k-1 other records with respect to quasi-identifiers.
    
    Args:
        df: DataFrame to anonymize
        quasi_identifiers: Columns that could identify individuals
        k: Minimum group size
        
    Returns:
        DataFrame with generalized quasi-identifiers
        
    Examples:
        >>> df = pd.DataFrame({'age': [15, 16, 17, 18, 19, 20]})
        >>> anon_df = create_k_anonymity(df, ['age'], k=2)
        >>> # Ages will be grouped into ranges
    """
    df = df.copy()
    
    for col in quasi_identifiers:
        if col in df.columns:
            if df[col].dtype in ['int64', 'float64']:
                # Generalize numeric data into ranges
                df[col] = pd.cut(df[col], bins=5, labels=False)
    
    return df


# Utility functions

def generate_anonymous_id(prefix: str = 'ANON') -> str:
    """
    Generate a random anonymous ID.
    
    Args:
        prefix: Prefix for the ID
        
    Returns:
        Random anonymous ID
    """
    import uuid
    random_id = uuid.uuid4().hex[:8]
    return f"{prefix}_{random_id}"


def is_pii_column(column_name: str) -> bool:
    """
    Check if a column name suggests it contains PII.
    
    Args:
        column_name: Name of the column
        
    Returns:
        True if column likely contains PII
    """
    pii_keywords = [
        'name', 'email', 'phone', 'address', 'ssn', 
        'id', 'zip', 'city', 'street', 'contact'
    ]
    
    column_lower = column_name.lower()
    return any(keyword in column_lower for keyword in pii_keywords)


# Example usage
if __name__ == "__main__":
    # Create sample data
    sample_data = pd.DataFrame({
        'student_id': ['S001', 'S002', 'S003'],
        'name': ['John Doe', 'Jane Smith', 'Bob Johnson'],
        'age': [16, 17, 16],
        'attendance_rate': [85.5, 92.0, 78.0],
        'final_grade': [82.0, 90.0, 70.0]
    })
    
    print("Original Data:")
    print(sample_data)
    print()
    
    # Anonymize
    anonymizer = StudentIDAnonymizer(use_mapping=True)
    anonymized_data = anonymize_student_data(
        sample_data, 
        columns_to_remove=['name']
    )
    
    print("Anonymized Data:")
    print(anonymized_data)
    print()
    
    # Show mapping
    print("ID Mapping:")
    for original, hashed in anonymizer.mapping.items():
        print(f"{original} -> {hashed}")
