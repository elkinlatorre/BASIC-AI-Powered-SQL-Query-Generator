
import sqlite3
import os
from typing import List, Tuple, Any, Optional

DB_NAME = "student.db"

def get_db_path() -> str:
    """Returns the absolute path to the database file."""
    current_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(current_dir, DB_NAME)

def init_db() -> None:
    """Initializes the database with the STUDENT table and sample data if it doesn't exist."""
    db_path = get_db_path()

    if os.path.exists(db_path):
        print("Database already exists")
        return

    print(f"Initializing database at: {db_path}")
    try:
        with sqlite3.connect(db_path) as conn:
            cursor = conn.cursor()
            
            # Create the table
            table_query = """
                CREATE TABLE IF NOT EXISTS STUDENT (
                    NAME VARCHAR(25), 
                    CLASS VARCHAR(25), 
                    SECTION VARCHAR(25), 
                    MARKS INT
                );
            """
            cursor.execute(table_query)
            
            # Insert sample data
            sample_data = [
                ('Adam', 'Gen ai', 'A', 90),
                ('Eva', 'excel', 'B', 100),
                ('Cain', 'word', 'A', 86),
                ('Abel', 'power point', 'A', 50),
                ('Moises', 'access', 'A', 35)
            ]
            
            cursor.executemany('INSERT INTO STUDENT VALUES (?, ?, ?, ?)', sample_data)
            conn.commit()
            
            # Verify data
            print("Database initialized with sample data:")
            cursor.execute('SELECT * FROM STUDENT')
            print(cursor.fetchall())
            
    except sqlite3.Error as e:
        print(f"Error initializing database: {e}")

def execute_query(sql: str) -> List[Tuple[Any, ...]]:
    """
    Executes a SQL query against the database.
    
    Args:
        sql: The SQL query string to execute.
        
    Returns:
        A list of rows (tuples) returned by the query.
    """
    db_path = get_db_path()
    print(f"Connecting to database: {db_path}")
    
    # Basic safety check (very distinct for demo purposes)
    if not sql.strip().upper().startswith("SELECT"):
        print("Safety Alert: Only SELECT statements are allowed in this demo.")
        return []

    try:
        with sqlite3.connect(db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(sql)
            rows = cursor.fetchall()
            return rows
    except sqlite3.OperationalError as e:
        print(f"SQLite error: {e}")
        return []
    except Exception as e:
        print(f"An error occurred: {e}")
        return []
