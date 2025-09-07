from psycopg2.extensions import connection
from psycopg2.extras import RealDictCursor

class ProfileRepository:
    def __init__(self, conn: connection):
        self.conn = conn

    def create_profile(self, user_id: int, full_name: str, age: int, birth_date):
        with self.conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("""
                INSERT INTO user_profiles (user_id, full_name, age, birth_date)
                VALUES (%s, %s, %s, %s)
                RETURNING id, user_id, full_name, age, birth_date;
            """, (user_id, full_name, age, birth_date))
            profile = cur.fetchone()
            self.conn.commit()
            return profile

    def get_profile_by_user(self, user_id: int):
        with self.conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("""
                SELECT id, user_id, full_name, age, birth_date
                FROM user_profiles WHERE user_id = %s;
            """, (user_id, ))
            return cur.fetchone()
