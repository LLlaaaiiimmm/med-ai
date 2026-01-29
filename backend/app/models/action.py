from beanie import Document
from pydantic import Field
from datetime import datetime
from typing import Optional
from bson import ObjectId
from app.utils.constants import ActionStatus, Priority


class Action(Document):
    alert_id: ObjectId = Field(..., index=True)
    title: str
    description: str
    status: ActionStatus = ActionStatus.PENDING
    priority: Priority = Priority.MEDIUM
    deadline: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    assigned_to: Optional[str] = None
    notes: Optional[str] = None
    
    class Settings:
        name = "actions"
        indexes = [
            "alert_id",
            "status",
            ("alert_id", "status"),
        ]
    
    class Config:
        json_schema_extra = {
            "example": {
                "title": "Renew License",
                "description": "Submit license renewal application",
                "status": "pending",
                "priority": "high",
                "deadline": "2024-02-10T00:00:00Z",
                "assigned_to": "John Doe"
            }
        }
