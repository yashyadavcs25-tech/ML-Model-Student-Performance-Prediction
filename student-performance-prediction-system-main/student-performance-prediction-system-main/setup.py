"""
Setup Script for Student Performance Prediction System

This script allows the project to be installed as a Python package.

Usage:
    pip install -e .  # Development mode
    pip install .     # Regular installation

"""

from setuptools import setup, find_packages
import os

# Read README for long description
def read_file(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        return f.read()

# Read requirements
def read_requirements():
    with open('requirements.txt', 'r') as f:
        return [line.strip() for line in f if line.strip() and not line.startswith('#')]

setup(
    name='student-performance-prediction',
    version='1.0.0',
    description='A data science system for predicting student academic performance',
    long_description=read_file('README.md'),
    long_description_content_type='text/markdown',
    author='Development Team',
    author_email='dev@example.com',
    url='https://github.com/yourusername/student-performance-prediction',
    license='MIT',
    
    # Package configuration
    packages=find_packages(exclude=['tests', 'docs', 'notebooks']),
    include_package_data=True,
    zip_safe=False,
    
    # Dependencies
    install_requires=read_requirements(),
    
    # Python version requirement
    python_requires='>=3.8',
    
    # Entry points for command-line scripts
    entry_points={
        'console_scripts': [
            'predict-student=src.prediction.predictor:main',
            'train-model=scripts.train_model:main',
            'setup-db=scripts.setup_database:main',
        ],
    },
    
    # Package classifiers
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Education',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Topic :: Scientific/Engineering :: Artificial Intelligence',
        'Topic :: Education',
    ],
    
    # Keywords
    keywords='machine-learning education prediction data-science student-performance',
    
    # Project URLs
    project_urls={
        'Documentation': 'https://docs.example.com',
        'Source': 'https://github.com/yourusername/student-performance-prediction',
        'Bug Reports': 'https://github.com/yourusername/student-performance-prediction/issues',
    },
)
