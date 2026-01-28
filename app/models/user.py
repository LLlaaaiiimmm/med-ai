from typing import Optional
from beanie import Document, Indexed
from pydantic import EmailStr, Field
from enum import Enum

class UserRole(str, Enum):
    OWNER = "owner"
    ADMIN = "admin"
    SUPPORT = "support"

class User(Document):
    email: Indexed(EmailStr, unique=True)
    hashed_password: str
    full_name: Optional[str] = None
    role: UserRole = UserRole.OWNER
    is_active: bool = True

    class Settings:
        name = "users"
