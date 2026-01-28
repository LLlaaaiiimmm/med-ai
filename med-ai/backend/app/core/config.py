from pydantic_settings import BaseSettings
from typing import List
import os

class Settings(BaseSettings):
    database_url: str = "postgresql://user:password@localhost:5432/riskmonitor"
    secret_key: str = "your-secret-key-here"
    jwt_secret: str = "your-jwt-secret-here"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    refresh_token_expire_minutes: int = 1440
    cors_origins: List[str] = []
    
    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()