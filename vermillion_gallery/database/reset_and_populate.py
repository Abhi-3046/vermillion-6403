"""
Reset database and recreate schema
"""
import os
import sys
import mysql.connector
from mysql.connector import Error

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from config.settings import Config

def reset_database():
    """Drop all tables and recreate schema"""
    try:
        # First, connect without specifying database to drop it
        conn = mysql.connector.connect(
            host=Config.MYSQL_HOST,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD
        )
        cursor = conn.cursor()
        
        print("Dropping database...")
        cursor.execute(f"DROP DATABASE IF EXISTS {Config.MYSQL_DB}")
        conn.commit()
        cursor.close()
        conn.close()
        print("Database dropped")
        
        # Now create it fresh
        conn = mysql.connector.connect(
            host=Config.MYSQL_HOST,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD
        )
        cursor = conn.cursor()
        
        print("Creating database...")
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {Config.MYSQL_DB} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
        conn.commit()
        cursor.close()
        conn.close()
        print("Database created")
        
        return True
    except Exception as e:
        print(f"Error in reset_database: {e}")
        import traceback
        traceback.print_exc()
        return False

def create_schema():
    """Create tables from schema.sql"""
    try:
        conn = mysql.connector.connect(
            host=Config.MYSQL_HOST,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD,
            database=Config.MYSQL_DB
        )
        cursor = conn.cursor()
        
        schema_path = os.path.join(os.path.dirname(__file__), 'schema.sql')
        with open(schema_path, 'r') as f:
            sql_script = f.read()
        
        # Remove comments and split by semicolon
        lines = []
        for line in sql_script.split('\n'):
            # Skip comment lines
            if not line.strip().startswith('--'):
                lines.append(line)
        
        sql_script = '\n'.join(lines)
        
        # Split and execute CREATE TABLE statements
        for statement in sql_script.split(';'):
            statement = statement.strip()
            if statement and not statement.startswith('USE'):
                print(f"Executing: {statement[:50]}...")
                cursor.execute(statement)
        
        conn.commit()
        cursor.close()
        conn.close()
        print("Schema tables created")
        return True
    except Exception as e:
        print(f"Error in create_schema: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    print("RESETTING DATABASE...\n")
    
    if reset_database() and create_schema():
        print("\nDatabase reset complete")
        print("Now run: python populate_gallery.py")
    else:
        print("\nDatabase reset failed")


