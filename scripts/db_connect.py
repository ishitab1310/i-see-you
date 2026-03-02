import psycopg2
import os

def connect():
    try:
        connection = psycopg2.connect(
            host="localhost",
            database="streaming_analytics",
            user="postgres",
            password=os.getenv("DB_PASSWORD")
        )
        print("Connection successful.")
        return connection
    except Exception as e:
        print("Connection failed:", e)

if __name__ == "__main__":
    conn = connect()
    if conn:
        conn.close()