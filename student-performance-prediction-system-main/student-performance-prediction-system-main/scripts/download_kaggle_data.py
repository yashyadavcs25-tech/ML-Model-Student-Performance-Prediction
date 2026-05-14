"""
Kaggle Data Download Script

This script downloads datasets from Kaggle using the Kaggle API.

Requirements:
- Kaggle account
- API credentials configured

Usage:
    python scripts/download_kaggle_data.py [dataset_name]


"""

import os
import sys
import argparse

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from config.config import KaggleConfig, EXTERNAL_DATA_DIR


def check_kaggle_credentials():
    """Check if Kaggle API credentials are configured"""
    kaggle_dir = os.path.expanduser('~/.kaggle')
    kaggle_json = os.path.join(kaggle_dir, 'kaggle.json')
    
    if os.path.exists(kaggle_json):
        print("✓ Kaggle credentials found")
        return True
    
    print("✗ Kaggle credentials not found")
    print("\nTo configure Kaggle API:")
    print("1. Go to https://www.kaggle.com/account")
    print("2. Click 'Create New API Token'")
    print("3. Move downloaded kaggle.json to ~/.kaggle/")
    print("4. Run: chmod 600 ~/.kaggle/kaggle.json")
    
    return False


def download_dataset(dataset_name=None, output_path=None):
    """
    Download dataset from Kaggle
    
    Args:
        dataset_name (str): Kaggle dataset name (e.g., 'username/dataset-name')
        output_path (str): Where to save the dataset
    
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        import kaggle
        
        # Use default dataset if none provided
        if dataset_name is None:
            dataset_name = KaggleConfig.DEFAULT_DATASET
            print(f"Using default dataset: {dataset_name}")
        
        # Use default output path if none provided
        if output_path is None:
            output_path = EXTERNAL_DATA_DIR
        
        # Create output directory
        os.makedirs(output_path, exist_ok=True)
        
        print(f"\n📥 Downloading dataset: {dataset_name}")
        print(f"📁 Saving to: {output_path}")
        print("\nThis may take a few minutes...")
        
        # Download dataset
        kaggle.api.dataset_download_files(
            dataset_name,
            path=output_path,
            unzip=True
        )
        
        print(f"\n✓ Dataset downloaded successfully!")
        print(f"📂 Files saved in: {output_path}")
        
        # List downloaded files
        files = os.listdir(output_path)
        print(f"\n📄 Downloaded files:")
        for f in files:
            filepath = os.path.join(output_path, f)
            size = os.path.getsize(filepath)
            size_mb = size / (1024 * 1024)
            print(f"   - {f} ({size_mb:.2f} MB)")
        
        return True
        
    except Exception as e:
        print(f"\n✗ Error downloading dataset: {str(e)}")
        return False


def list_popular_datasets():
    """List some popular student performance datasets"""
    datasets = [
        {
            'name': 'spscientist/students-performance-in-exams',
            'description': 'Student Performance in Exams'
        },
        {
            'name': 'dipam7/student-grade-prediction',
            'description': 'Student Grade Prediction Dataset'
        },
        {
            'name': 'larsen0966/student-performance-data-set',
            'description': 'Student Performance Data Set'
        }
    ]
    
    print("\n📊 Popular Student Performance Datasets:")
    print("=" * 60)
    for ds in datasets:
        print(f"\n Dataset: {ds['name']}")
        print(f"   {ds['description']}")
    print("\n" + "=" * 60)


def main():
    """Main function"""
    parser = argparse.ArgumentParser(
        description='Download datasets from Kaggle'
    )
    parser.add_argument(
        'dataset',
        nargs='?',
        help='Kaggle dataset name (e.g., username/dataset-name)'
    )
    parser.add_argument(
        '--output',
        '-o',
        help='Output directory',
        default=None
    )
    parser.add_argument(
        '--list',
        '-l',
        action='store_true',
        help='List popular datasets'
    )
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("KAGGLE DATA DOWNLOAD SCRIPT")
    print("=" * 60)
    
    # List datasets if requested
    if args.list:
        list_popular_datasets()
        return
    
    # Check credentials
    if not check_kaggle_credentials():
        sys.exit(1)
    
    # Download dataset
    success = download_dataset(args.dataset, args.output)
    
    if success:
        print("\n✅ Download completed successfully!")
        print("\nNext steps:")
        print("1. Check the downloaded files")
        print("2. Load data using: python -c 'import pandas as pd; df = pd.read_csv(...)'")
        print("3. Or use the web interface to upload")
        sys.exit(0)
    else:
        print("\n❌ Download failed!")
        sys.exit(1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nDownload cancelled by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n\nUnexpected error: {str(e)}")
        sys.exit(1)
