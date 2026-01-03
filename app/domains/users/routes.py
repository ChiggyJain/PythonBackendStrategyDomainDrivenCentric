from fastapi import APIRouter
from app.domains.users.service import UserService

router = APIRouter(prefix="/users")

@router.get("/{user_id}")
async def get_user(user_id: int):
    return await UserService().get_user(user_id)