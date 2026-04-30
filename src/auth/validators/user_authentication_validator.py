from pydantic import BaseModel, EmailStr, constr
from fastapi import HTTPException, status

class UserRegister(BaseModel):
    email: EmailStr
    password: constr(min_length=8)

class UserLogin(BaseModel):
    email: EmailStr
    password: str

async def validate_user_registration(user: UserRegister):
    # Here you can add additional checks, e.g., if email already exists
    if False:  # Replace with actual condition
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

async def validate_user_login(user: UserLogin):
    # Here you can add checks for user existence and password correctness
    if False:  # Replace with actual condition
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )