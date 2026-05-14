"""
Database Setup Script

This script initializes the MySQL database for the Student Performance
Prediction System.

Usage:
    python scripts/setup_database.py

Features:
- Creates database if it doesn't exist
- Creates all required tables
- Initializes indexes
- Validates setup

"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pymysql
from config.config import DatabaseConfig
from config.database_config import DatabaseConnection, initialize_database, check_database_health


def create_database():
    """Create database if it doesn't exist"""
    print("=" * 60)
    print("STUDENT PERFORMANCE PREDICTION SYSTEM")
    print("Database Setup Script")
    print("=" * 60)
    print()
    
    try:
        # Connect to MySQL (without specifying database)
        print(f"Connecting to MySQL server at {DatabaseConfig.DB_HOST}...")
        connection = pymysql.connect(
            host=DatabaseConfig.DB_HOST,
            port=DatabaseConfig.DB_PORT,
            user=DatabaseConfig.DB_USER,
            password=DatabaseConfig.DB_PASSWORD
        )
        
        cursor = connection.cursor()
        
        # Create database
        print(f"Creating database '{DatabaseConfig.DB_NAME}'...")
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DatabaseConfig.DB_NAME}")
        print(f"✓ Database '{DatabaseConfig.DB_NAME}' created/verified")
        
        # Use the database
        cursor.execute(f"USE {DatabaseConfig.DB_NAME}")
        
        cursor.close()
        connection.close()
        
        return True
        
    except pymysql.Error as e:
        print(f"✗ Error creating database: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False


def setup_tables():
    """Setup all database tables"""
    print("\nInitializing database tables...")
    
    try:
        if initialize_database():
            print("✓ All tables created successfully")
            return True
        else:
            print("✗ Failed to create tables")
            return False
    except Exception as e:
        print(f"✗ Error setting up tables: {e}")
        return False


def verify_setup():
    """Verify database setup"""
    print("\nVerifying database setup...")
    
    try:
        health = check_database_health()
        
        print("\nDatabase Health Check:")
        print(f"  Connection: {'✓ OK' if health['connection'] else '✗ Failed'}")
        print(f"  Tables Exist: {'✓ OK' if health['tables_exist'] else '✗ Failed'}")
        print(f"  Can Query: {'✓ OK' if health['can_query'] else '✗ Failed'}")
        
        all_good = all(health.values())
        
        if all_good:
            print("\n" + "=" * 60)
            print("DATABASE SETUP COMPLETED SUCCESSFULLY!")
            print("=" * 60)
            print("\nYou can now:")
            print("  1. Upload student data")
            print("  2. Train models")
            print("  3. Make predictions")
            print("\nRun the application: python web_app/app.py")
        else:
            print("\n" + "=" * 60)
            print("DATABASE SETUP INCOMPLETE")
            print("=" * 60)
            print("\nPlease check the errors above and try again.")
        
        return all_good
        
    except Exception as e:
        print(f"✗ Error verifying setup: {e}")
        return False


def show_connection_info():
    """Display connection information"""
    print("\nDatabase Connection Information:")
    print("-" * 40)
    print(f"  Host: {DatabaseConfig.DB_HOST}")
    print(f"  Port: {DatabaseConfig.DB_PORT}")
    print(f"  Database: {DatabaseConfig.DB_NAME}")
    print(f"  User: {DatabaseConfig.DB_USER}")
    print("-" * 40)


def main():
    """Main setup function"""
    print("\nStarting database setup process...\n")
    
    # Show connection info
    show_connection_info()
    
    # Step 1: Create database
    if not create_database():
        print("\nSetup failed at database creation step.")
        sys.exit(1)
    
    # Step 2: Create tables
    if not setup_tables():
        print("\nSetup failed at table creation step.")
        sys.exit(1)
    
    # Step 3: Verify setup
    if not verify_setup():
        print("\nSetup completed but verification failed.")
        sys.exit(1)
    
    print("\nSetup process completed successfully!")
    sys.exit(0)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nSetup interrupted by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n\nUnexpected error: {e}")
        sys.exit(1)
