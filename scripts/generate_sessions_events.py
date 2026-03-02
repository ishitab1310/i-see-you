import random
from datetime import datetime, timedelta
from faker import Faker
from db_connect import connect

fake = Faker()

DEVICES = ["mobile", "web", "tablet"]
EVENT_TYPES = ["play", "pause", "stop", "like", "share"]

def get_user_ids(connection):
    cursor = connection.cursor()
    cursor.execute("SELECT user_id FROM users;")
    ids = [row[0] for row in cursor.fetchall()]
    cursor.close()
    return ids

def generate_sessions_and_events(user_ids):
    sessions = []
    events = []

    for user_id in user_ids:
        session_count = random.randint(1, 5)

        for _ in range(session_count):
            start_time = fake.date_time_between(start_date="-30d", end_date="now")
            end_time = start_time + timedelta(minutes=random.randint(5, 180))
            device = random.choice(DEVICES)

            sessions.append((user_id, start_time, end_time, device))

    return sessions

def insert_sessions(connection, sessions):
    cursor = connection.cursor()
    query = """
        INSERT INTO sessions (user_id, session_start, session_end, device)
        VALUES (%s, %s, %s, %s)
        RETURNING session_id;
    """
    session_ids = []

    for session in sessions:
        cursor.execute(query, session)
        session_ids.append(cursor.fetchone()[0])

    connection.commit()
    cursor.close()
    return session_ids

def generate_events(session_ids):
    events = []

    for session_id in session_ids:
        event_count = random.randint(5, 20)

        for _ in range(event_count):
            event_type = random.choice(EVENT_TYPES)
            content_id = random.randint(1, 1000)
            event_time = fake.date_time_between(start_date="-30d", end_date="now")

            events.append((session_id, event_type, content_id, event_time))

    return events

def insert_events(connection, events):
    cursor = connection.cursor()
    query = """
        INSERT INTO events (session_id, event_type, content_id, event_timestamp)
        VALUES (%s, %s, %s, %s)
    """
    cursor.executemany(query, events)
    connection.commit()
    cursor.close()

if __name__ == "__main__":
    conn = connect()
    if conn:
        print("Fetching users...")
        user_ids = get_user_ids(conn)

        print("Generating sessions...")
        sessions = generate_sessions_and_events(user_ids)

        print("Inserting sessions...")
        session_ids = insert_sessions(conn, sessions)

        print("Generating events...")
        events = generate_events(session_ids)

        print("Inserting events...")
        insert_events(conn, events)

        print("Done.")
        conn.close()