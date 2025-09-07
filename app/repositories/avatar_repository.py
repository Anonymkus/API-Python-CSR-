from psycopg2.extensions import connection
from psycopg2.extras import RealDictCursor

class AvatarRepository:
    def __init__(self, conn: connection):
        self.conn = conn

    def create_avatar(self, user_id: int, image_url: str):
        with self.conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("""
                INSERT INTO avatars (user_id, image_url)
                VALUES (%s, %s)
                RETURNING id, user_id, image_url;
            """, (user_id, image_url))
            avatar = cur.fetchone()
            self.conn.commit()
            return avatar

    def get_avatar_by_user(self, user_id: int):
        with self.conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("""
                SELECT id, user_id, image_url
                FROM avatars WHERE user_id = %s;
            """, (user_id, ))
            return cur.fetchone()
