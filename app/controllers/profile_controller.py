from fastapi import APIRouter, Depends
from app.models.db import get_db_connection
from app.services.profile_service import ProfileService
from app.schemas.profile_schema import ProfileCreate, ProfileResponse

router = APIRouter(prefix="/profiles", tags=["Profiles"])

def get_service(conn=Depends(get_db_connection)):
    return ProfileService(conn)

@router.post("/", response_model=ProfileResponse)
def create_profile(profile: ProfileCreate, service: ProfileService = Depends(get_service)):
    return service.create_profile(profile)

@router.get("/{user_id}", response_model=ProfileResponse | None)
def get_profile(user_id: int, service: ProfileService = Depends(get_service)):
    return service.get_profile(user_id)
