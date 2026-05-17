"""
Create the Vermillion Gallery database schema by executing `schema.sql`.
"""
import os
import MySQLdb
from dotenv import load_dotenv

# Load env from config/.env
env_path = os.path.join(os.path.dirname(__file__), '..', 'config', '.env')
load_dotenv(env_path)

def create_schema():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    schema_path = os.path.join(script_dir, 'schema.sql')

    print('Connecting to MySQL...')
    try:
        db = MySQLdb.connect(
            host=os.getenv('MYSQL_HOST', 'localhost'),
            user=os.getenv('MYSQL_USER', 'root'),
            password=os.getenv('MYSQL_PASSWORD', '')
        )
        cursor = db.cursor()

        print('Executing schema.sql...')
        with open(schema_path, 'r', encoding='utf-8') as f:
            schema_sql = f.read()

        # Execute statements
        for statement in schema_sql.split(';'):
            if statement.strip():
                cursor.execute(statement)

        db.commit()
        print('Schema created successfully.')
    except Exception as e:
        print('Error creating schema:', e)
    finally:
        try:
            cursor.close()
            db.close()
        except Exception:
            pass

if __name__ == '__main__':
    create_schema()
