import psycopg2

try:
    conn = psycopg2.connect(dbname='postgres',
                            user='postgres',
                            host='localhost',
                            password='password')
    print("Connection successful!")
    conn.close()
except psycopg2.OperationalError as e:
    print(f"Connection failed: {e}")
