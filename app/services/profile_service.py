from app.repositories.profile_repository import ProfileRepository
from app.schemas.profile_schema import ProfileCreate

class ProfileService:
    def __init__(self, conn):
        self.repo = ProfileRepository(conn)

    def create_profile(self, profile_data: ProfileCreate):
        return self.repo.create_profile(
            profile_data.user_id,
            profile_data.full_name,
            profile_data.age,
            profile_data.birth_date
        )

    def get_profile(self, user_id: int):
        return self.repo.get_profile_by_user(user_id)
