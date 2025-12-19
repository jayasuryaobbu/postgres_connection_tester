import os
import psycopg2
from dotenv import load_dotenv

def test_connection():
    """
    Tests the connection to the PostgreSQL database using credentials from environment variables.
    """
    load_dotenv()

    db_name = os.getenv('DB_NAME')
    db_user = os.getenv('DB_USER')
    db_host = os.getenv('DB_HOST')
    db_password = os.getenv('DB_PASSWORD')
    db_port = os.getenv('DB_PORT', '5432')

    if not all([db_name, db_user, db_host, db_password]):
        print("Error: Missing database configuration. Please check your .env file.")
        return

    try:
        conn = psycopg2.connect(
            dbname=db_name,
            user=db_user,
            host=db_host,
            password=db_password,
            port=db_port
        )
        print(f"Connection to '{db_name}' at '{db_host}' successful!")
        conn.close()
    except psycopg2.OperationalError as e:
        print(f"Connection failed: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    test_connection()
