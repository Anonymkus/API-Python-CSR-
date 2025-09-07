from app.repositories.avatar_repository import AvatarRepository
from app.schemas.avatar_schema import AvatarCreate

class AvatarService:
    def __init__(self, conn):
        self.repo = AvatarRepository(conn)

    def create_avatar(self, avatar_data: AvatarCreate):
        return self.repo.create_avatar(
            avatar_data.user_id,
            avatar_data.image_url
        )

    def get_avatar(self, user_id: int):
        return self.repo.get_avatar_by_user(user_id)
