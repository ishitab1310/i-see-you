import psycopg2
from faker import Faker
import random
from datetime import datetime, timedelta
from db_connect import connect

fake = Faker()

def generate_users(n):
    users = []
    for _ in range(n):
        name = fake.name()
        email = fake.unique.email()
        signup_date = fake.date_between(start_date="-2y", end_date="today")
        country = fake.country()
        users.append((name, email, signup_date, country))
    return users

def insert_users(connection, users):
    cursor = connection.cursor()
    query = """
        INSERT INTO users (name, email, signup_date, country)
        VALUES (%s, %s, %s, %s)
    """
    cursor.executemany(query, users)
    connection.commit()
    cursor.close()

if __name__ == "__main__":
    conn = connect()
    if conn:
        print("Generating users...")
        users = generate_users(10000)
        print("Inserting into database...")
        insert_users(conn, users)
        print("Done.")
        conn.close()