from fastapi import APIRouter, Depends
from typing import List
from app.models.db import get_db_connection
from app.services.user_service import UserService
from app.schemas.user_schema import UserCreate, UserResponse

router = APIRouter(prefix="/users", tags=["Users"])

def get_service(conn=Depends(get_db_connection)):
    return UserService(conn)

@router.post("/", response_model=UserResponse)
def create_user(user: UserCreate, service: UserService = Depends(get_service)):
    return service.register_user(user)

@router.get("/{login}", response_model=UserResponse | None)
def get_user(login: str, service: UserService = Depends(get_service)):
    return service.get_user(login)

@router.get("/users/", response_model=List[UserResponse])
def get_all_users():
    return UserService.get_all_users()
