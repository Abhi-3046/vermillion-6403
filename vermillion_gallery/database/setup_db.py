import os
import MySQLdb
from dotenv import load_dotenv

# Load environment variables from config/.env
env_path = os.path.join(os.path.dirname(__file__), '..', 'config', '.env')
load_dotenv(env_path)

def setup_database():
    print("Connecting to MySQL...")
    
    # Get the directory where this script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    try:
        # Connect without selecting a database first, so we can create it
        db = MySQLdb.connect(
            host=os.getenv('MYSQL_HOST', 'localhost'),
            user=os.getenv('MYSQL_USER', 'root'),
            password=os.getenv('MYSQL_PASSWORD', '')
        )
        cursor = db.cursor()
        
        print("Executing schema.sql...")
        schema_path = os.path.join(script_dir, 'schema.sql')
        with open(schema_path, 'r', encoding='utf-8') as f:
            schema_sql = f.read()
            
        # Split by statements
        for statement in schema_sql.split(';'):
            if statement.strip():
                cursor.execute(statement)
        
        print("Executing seed.sql...")
        seed_path = os.path.join(script_dir, 'seed.sql')
        with open(seed_path, 'r', encoding='utf-8') as f:
            seed_sql = f.read()
            
        for statement in seed_sql.split(';'):
            if statement.strip():
                cursor.execute(statement)
                
        db.commit()
        print("Database setup complete! You can now run app.py")
        
    except Exception as e:
        print(f"Error connecting or executing: {e}")
        print("\nMake sure your MySQL server is actually turned on and running!")

if __name__ == "__main__":
    setup_database()
