"""
Tests for data processing module
"""

import pytest
import pandas as pd
from src.data_processing.data_cleaner import clean_data


def test_clean_data():
    """Test data cleaning"""
    df = pd.DataFrame({
        'age': [16, 17, None],
        'grade': [85, 90, 78]
    })
    result = clean_data(df)
    assert result.isnull().sum().sum() == 0


if __name__ == "__main__":
    pytest.main([__file__])
