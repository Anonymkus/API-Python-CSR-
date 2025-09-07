from psycopg2.extensions import connection
from psycopg2.extras import RealDictCursor
from app.models.db import get_db_connection

class UserRepository:
    def __init__(self, conn: connection):
        self.conn = conn

    def create_user(self, login: str, password_hash: str, user_role: str):
        with self.conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("""
                INSERT INTO users (login, password_hash, user_role, created_time)
                VALUES (%s, %s, %s, NOW())
                RETURNING id, login, user_role, created_time;
            """, (login, password_hash, user_role))
            user = cur.fetchone()
            self.conn.commit()
            return user

    @staticmethod
    def get_user_by_login(login: str):
        conn = get_db_connection()
        try:
            with conn.cursor() as cur:
                cur.execute("SELECT * FROM users WHERE login = %s", (login, ))
                return cur.fetchone()
        finally:
            conn.close()

    @staticmethod
    def get_all_users():
        conn = get_db_connection()
        try:
            with conn.cursor() as cur:
                cur.execute("""
                    SELECT id, login, user_role, created_time
                    FROM users
                """)
                users = cur.fetchall()
                return users
        finally:
            conn.close()
