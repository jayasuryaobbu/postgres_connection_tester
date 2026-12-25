import os
import sys
from contextlib import closing

import psycopg2
from dotenv import load_dotenv

REQUIRED = ("DB_NAME", "DB_USER", "DB_HOST", "DB_PASSWORD")


def test_connection():
    """
    Tests the connection to the PostgreSQL database using credentials from environment variables.
    Returns True on success, False otherwise.
    """
    load_dotenv()

    missing = [name for name in REQUIRED if not os.getenv(name)]
    if missing:
        print(f"Error: Missing settings in .env: {', '.join(missing)}")
        return False

    db_name = os.getenv("DB_NAME")
    db_host = os.getenv("DB_HOST")

    try:
        with closing(psycopg2.connect(
            dbname=db_name,
            user=os.getenv("DB_USER"),
            host=db_host,
            password=os.getenv("DB_PASSWORD"),
            port=os.getenv("DB_PORT") or "5432",
            connect_timeout=10,
        )) as conn, conn.cursor() as cursor:
            cursor.execute("SELECT version()")
            version = cursor.fetchone()[0]
    except psycopg2.Error as e:
        print(f"Connection failed: {e}")
        return False

    print(f"Connection to '{db_name}' at '{db_host}' successful!")
    print(f"Server: {version}")
    return True


if __name__ == "__main__":
    sys.exit(0 if test_connection() else 1)
