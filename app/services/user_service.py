from passlib.hash import bcrypt
from app.repositories.user_repository import UserRepository
from app.schemas.user_schema import UserCreate

class UserService:
    def __init__(self, conn):
        self.repo = UserRepository(conn)

    def register_user(self, user_data: UserCreate):
        password_hash = bcrypt.hash(user_data.password_hash)
        return self.repo.create_user(user_data.login, password_hash, user_data.user_role)

    def get_user(self, login: str):
        return self.repo.get_user_by_login(login)

    def get_all_users():
        return UserRepository.get_all_users()

