from beanie import Document
from pydantic import Field
from datetime import datetime
from typing import Optional, List
from bson import ObjectId
from app.utils.constants import AlertStatus, Priority


class Comment(Document):
    user_id: ObjectId
    text: str
    created_at: datetime = Field(default_factory=datetime.utcnow)


class Alert(Document):
    establishment_id: ObjectId = Field(..., index=True)
    risk_id: ObjectId = Field(..., index=True)
    title: str
    description: str
    status: AlertStatus = AlertStatus.ACTIVE
    priority: Priority = Priority.MEDIUM
    is_read: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow)
    due_date: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    notes: Optional[str] = None
    comments: List[Comment] = Field(default_factory=list)
    
    class Settings:
        name = "alerts"
        indexes = [
            "establishment_id",
            "risk_id",
            "status",
            "priority",
            ("establishment_id", "status"),
        ]
    
    class Config:
        json_schema_extra = {
            "example": {
                "title": "License Expiring Soon",
                "description": "Your liquor license will expire in 30 days",
                "status": "active",
                "priority": "high",
                "is_read": False,
                "due_date": "2024-02-15T00:00:00Z"
            }
        }
