"""
Visualization Module

Create charts and graphs for data exploration.
"""

import matplotlib.pyplot as plt
import seaborn as sns


def plot_distribution(df, column):
    """Plot distribution of a column"""
    plt.figure(figsize=(10, 6))
    df[column].hist(bins=30, edgecolor='black')
    plt.title(f'Distribution of {column}')
    plt.xlabel(column)
    plt.ylabel('Frequency')
    return plt


def plot_correlation_heatmap(df):
    """Plot correlation heatmap"""
    plt.figure(figsize=(12, 10))
    corr = df.corr()
    sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm')
    plt.title('Correlation Matrix')
    return plt


def plot_scatter(df, x, y):
    """Create scatter plot"""
    plt.figure(figsize=(10, 6))
    plt.scatter(df[x], df[y], alpha=0.5)
    plt.xlabel(x)
    plt.ylabel(y)
    plt.title(f'{x} vs {y}')
    return plt


if __name__ == "__main__":
    print("Visualization Module Ready")
