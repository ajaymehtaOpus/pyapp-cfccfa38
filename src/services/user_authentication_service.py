from passlib.context import CryptContext
from sqlalchemy.orm import Session
from ..models import User
from ..schemas.user_authentication_schema import UserCreate, UserLogin

pwd_context = CryptContext(schemes=['bcrypt'], deprecated='auto')

class UserAuthenticationService:
    @staticmethod
    async def register_user(user: UserCreate):
        hashed_password = pwd_context.hash(user.password)
        db_user = User(email=user.email, password_hash=hashed_password, role='student')
        # Add user to the database (session handling omitted for brevity)
        return db_user

    @staticmethod
    async def login_user(user: UserLogin):
        db_user = await User.get_user_by_email(user.email)
        if db_user and pwd_context.verify(user.password, db_user.password_hash):
            return 'jwt_token_placeholder'  # Replace with actual JWT token generation logic
        return None