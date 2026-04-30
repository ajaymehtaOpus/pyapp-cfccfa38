from fastapi import APIRouter, HTTPException, Depends
from ..services.user_authentication_service import UserAuthenticationService
from ..schemas.user_authentication_schema import UserCreate, UserLogin, UserResponse

router = APIRouter()

@router.post('/register', response_model=UserResponse)
async def register_user(user: UserCreate):
    return await UserAuthenticationService.register_user(user)

@router.post('/login', response_model=UserResponse)
async def login_user(user: UserLogin):
    token = await UserAuthenticationService.login_user(user)
    if not token:
        raise HTTPException(status_code=400, detail='Invalid credentials')
    return {'access_token': token, 'token_type': 'bearer'}