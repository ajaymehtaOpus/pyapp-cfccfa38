from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from src.auth.schemas import UserCreate, User
from src.auth.models import User as UserModel
from src.auth.utils import create_access_token

router = APIRouter()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

@router.post("/register", response_model=User)
async def register(user: UserCreate):
    # Logic to register a user
    pass

@router.post("/token")
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    # Logic to authenticate user and return JWT
    pass