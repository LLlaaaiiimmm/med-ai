from datetime import datetime
from typing import Optional, Tuple
from app.models.user import User
from app.utils.security import (
    verify_password,
    get_password_hash,
    create_access_token,
    create_refresh_token,
    decode_token
)
from app.schemas.user import UserCreate
from bson import ObjectId


class AuthService:
    @staticmethod
    async def register_user(user_data: UserCreate) -> User:
        existing_user = await User.find_one(User.email == user_data.email)
        if existing_user:
            raise ValueError("Email already registered")
        
        user = User(
            email=user_data.email,
            password_hash=get_password_hash(user_data.password),
            name=user_data.name,
            phone=user_data.phone,
            company_name=user_data.company_name
        )
        
        await user.insert()
        return user
    
    @staticmethod
    async def authenticate_user(email: str, password: str) -> Optional[User]:
        user = await User.find_one(User.email == email)
        if not user:
            return None
        
        if not verify_password(password, user.password_hash):
            return None
        
        user.last_login = datetime.utcnow()
        await user.save()
        
        return user
    
    @staticmethod
    def create_tokens(user_id: str) -> Tuple[str, str]:
        access_token = create_access_token({"sub": user_id})
        refresh_token = create_refresh_token({"sub": user_id})
        return access_token, refresh_token
    
    @staticmethod
    async def refresh_access_token(refresh_token: str) -> Optional[str]:
        payload = decode_token(refresh_token)
        if not payload or payload.get("type") != "refresh":
            return None
        
        user_id = payload.get("sub")
        if not user_id:
            return None
        
        user = await User.get(ObjectId(user_id))
        if not user or user.status != "active":
            return None
        
        access_token = create_access_token({"sub": user_id})
        return access_token
    
    @staticmethod
    async def change_password(user: User, old_password: str, new_password: str) -> bool:
        if not verify_password(old_password, user.password_hash):
            return False
        
        user.password_hash = get_password_hash(new_password)
        await user.save()
        return True
    
    @staticmethod
    async def reset_password(email: str, new_password: str) -> bool:
        user = await User.find_one(User.email == email)
        if not user:
            return False
        
        user.password_hash = get_password_hash(new_password)
        await user.save()
        return True
