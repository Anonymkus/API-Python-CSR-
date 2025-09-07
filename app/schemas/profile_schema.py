from pydantic import BaseModel
from datetime import date

class ProfileCreate(BaseModel):
    user_id: int
    full_name: str
    age: int
    birth_date: date

class ProfileResponse(BaseModel):
    id: int
    user_id: int
    full_name: str
    age: int
    birth_date: date