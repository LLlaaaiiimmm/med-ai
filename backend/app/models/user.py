from beanie import Document
from pydantic import EmailStr, Field
from datetime import datetime
from typing import Optional
from app.utils.constants import UserRole, UserStatus, Language, Theme


class UserSettings(Document):
    language: Language = Language.RU
    notifications_enabled: bool = True
    theme: Theme = Theme.SYSTEM
    timezone: str = "Europe/Moscow"


class User(Document):
    email: EmailStr = Field(..., unique=True, index=True)
    password_hash: str
    name: str
    phone: Optional[str] = None
    company_name: Optional[str] = None
    role: UserRole = UserRole.OWNER
    status: UserStatus = UserStatus.ACTIVE
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    last_login: Optional[datetime] = None
    settings: UserSettings = Field(default_factory=UserSettings)
    
    class Settings:
        name = "users"
        indexes = [
            "email",
        ]
    
    class Config:
        json_schema_extra = {
            "example": {
                "email": "owner@example.com",
                "name": "John Doe",
                "phone": "+79001234567",
                "company_name": "Best Lounge",
                "role": "owner",
                "status": "active"
            }
        }
