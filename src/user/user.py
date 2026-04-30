from fastapi import APIRouter, Depends
from src.auth.utils import get_current_user
from src.user.schemas import User

router = APIRouter()

@router.get("/me", response_model=User)
async def read_users_me(current_user: User = Depends(get_current_user)):
    return current_user