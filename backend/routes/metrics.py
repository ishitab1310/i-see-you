from fastapi import APIRouter
from sqlalchemy import text
from backend.database import SessionLocal

router = APIRouter()

@router.get("/metrics/dau")
def get_daily_active_users():
    db = SessionLocal()
    try:
        query = text("""
            SELECT 
                DATE(session_start) AS activity_date,
                COUNT(DISTINCT user_id) AS daily_active_users
            FROM sessions
            GROUP BY activity_date
            ORDER BY activity_date;
        """)
        result = db.execute(query).fetchall()

        return {
            str(row[0]): row[1]
            for row in result
        }
    finally:
        db.close()


@router.get("/metrics/device-distribution")
def get_device_distribution():
    db = SessionLocal()
    try:
        query = text("""
            SELECT device, COUNT(*) as session_count
            FROM sessions
            GROUP BY device
            ORDER BY session_count DESC;
        """)
        result = db.execute(query).fetchall()

        return {
            row[0]: row[1]
            for row in result
        }
    finally:
        db.close()


@router.get("/metrics/retention-7day")
def get_7day_retention():
    db = SessionLocal()
    try:
        query = text("""
            WITH first_session AS (
                SELECT user_id, MIN(DATE(session_start)) AS first_day
                FROM sessions
                GROUP BY user_id
            ),
            retained_users AS (
                SELECT DISTINCT s.user_id
                FROM sessions s
                JOIN first_session f
                ON s.user_id = f.user_id
                WHERE DATE(s.session_start) = f.first_day + INTERVAL '7 days'
            )
            SELECT 
                ROUND(
                    (SELECT COUNT(*) FROM retained_users)::numeric /
                    (SELECT COUNT(*) FROM first_session) * 100,
                    2
                ) AS retention_percentage;
        """)
        
        result = db.execute(query).fetchone()

        return {
            "7_day_retention_percent": float(result[0]) if result[0] else 0
        }
    finally:
        db.close()

@router.get("/metrics/avg-session-duration")
def get_avg_session_duration():
    db = SessionLocal()
    try:
        query = text("""
            SELECT AVG(
                EXTRACT(EPOCH FROM (session_end - session_start))
            )
            FROM sessions;
        """)

        result = db.execute(query).fetchone()

        return {
            "average_session_seconds": round(float(result[0]), 2) if result[0] else 0
        }
    finally:
        db.close()

@router.get("/metrics/power-users")
def get_power_users():
    db = SessionLocal()
    try:
        query = text("""
            SELECT s.user_id, COUNT(*) AS total_events
            FROM events e
            JOIN sessions s 
                ON e.session_id = s.session_id
            GROUP BY s.user_id
            ORDER BY total_events DESC
            LIMIT 50;
        """)

        result = db.execute(query).fetchall()

        return [
            {"user_id": row[0], "total_events": row[1]}
            for row in result
        ]
    finally:
        db.close()

@router.get("/metrics/wau")
def get_weekly_active_users():
    db = SessionLocal()
    try:
        query = text("""
            SELECT COUNT(DISTINCT user_id)
            FROM sessions
            WHERE session_start >= NOW() - INTERVAL '7 days';
        """)
        result = db.execute(query).fetchone()

        return {
            "weekly_active_users": int(result[0]) if result[0] else 0
        }
    finally:
        db.close()


@router.get("/metrics/mau")
def get_monthly_active_users():
    db = SessionLocal()
    try:
        query = text("""
            SELECT COUNT(DISTINCT user_id)
            FROM sessions
            WHERE session_start >= NOW() - INTERVAL '30 days';
        """)
        result = db.execute(query).fetchone()

        return {
            "monthly_active_users": int(result[0]) if result[0] else 0
        }
    finally:
        db.close()

@router.get("/metrics/stickiness")
def get_stickiness():
    db = SessionLocal()
    try:
        query = text("""
            WITH latest_day AS (
                SELECT MAX(DATE(session_start)) AS max_day
                FROM sessions
            ),
            dau_calc AS (
                SELECT COUNT(DISTINCT user_id) AS dau
                FROM sessions
                WHERE DATE(session_start) = (SELECT max_day FROM latest_day)
            ),
            mau_calc AS (
                SELECT COUNT(DISTINCT user_id) AS mau
                FROM sessions
                WHERE DATE(session_start) >= 
                    (SELECT max_day FROM latest_day) - INTERVAL '30 days'
            )
            SELECT 
                (SELECT dau FROM dau_calc) AS dau,
                (SELECT mau FROM mau_calc) AS mau,
                ROUND(
                    (SELECT dau FROM dau_calc)::numeric /
                    NULLIF((SELECT mau FROM mau_calc), 0),
                    4
                ) AS stickiness_ratio;
        """)

        result = db.execute(query).fetchone()

        return {
            "dau": int(result[0]) if result[0] else 0,
            "mau": int(result[1]) if result[1] else 0,
            "stickiness_ratio": float(result[2]) if result[2] else 0
        }

    finally:
        db.close()