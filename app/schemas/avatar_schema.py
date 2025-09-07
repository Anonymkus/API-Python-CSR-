from pydantic import BaseModel

class AvatarCreate(BaseModel):
    user_id: int
    image_url: str

class AvatarResponse(BaseModel):
    id: int
    user_id: int
    image_url: str
