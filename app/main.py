from fastapi import FastAPI
from app.controllers import user_controller, profile_controller, avatar_controller

app = FastAPI(title="User API")

app.include_router(user_controller.router)
app.include_router(profile_controller.router)
app.include_router(avatar_controller.router)