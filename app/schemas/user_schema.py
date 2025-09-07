from pydantic import BaseModel
from datetime import datetime

class UserCreate(BaseModel):
    login: str
    password_hash: str
    user_role: str

class UserResponse(BaseModel):
    id: int
    login: str
    user_role: str
    created_time: datetime