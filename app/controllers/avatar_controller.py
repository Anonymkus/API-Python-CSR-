from fastapi import APIRouter, Depends
from app.models.db import get_db_connection
from app.services.avatar_service import AvatarService
from app.schemas.avatar_schema import AvatarCreate, AvatarResponse

router = APIRouter(prefix="/avatars", tags=["Avatars"])

def get_service(conn=Depends(get_db_connection)):
    return AvatarService(conn)

@router.post("/", response_model=AvatarResponse)
def create_avatar(avatar: AvatarCreate, service: AvatarService = Depends(get_service)):
    return service.create_avatar(avatar)

@router.get("/{user_id}", response_model=AvatarResponse | None)
def get_avatar(user_id: int, service: AvatarService = Depends(get_service)):
    return service.get_avatar(user_id)
