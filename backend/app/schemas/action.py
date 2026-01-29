from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List
from app.utils.constants import ActionStatus, Priority


class ActionCreate(BaseModel):
    alert_id: str
    title: str = Field(..., min_length=2)
    description: str = Field(..., min_length=10)
    priority: Priority = Priority.MEDIUM
    deadline: Optional[datetime] = None
    assigned_to: Optional[str] = None
    notes: Optional[str] = None


class ActionUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=2)
    description: Optional[str] = Field(None, min_length=10)
    priority: Optional[Priority] = None
    deadline: Optional[datetime] = None
    assigned_to: Optional[str] = None
    notes: Optional[str] = None


class ActionStatusUpdate(BaseModel):
    status: ActionStatus


class ActionResponse(BaseModel):
    id: str
    alert_id: str
    title: str
    description: str
    status: ActionStatus
    priority: Priority
    deadline: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
    assigned_to: Optional[str] = None
    notes: Optional[str] = None
    
    class Config:
        from_attributes = True


class ActionListResponse(BaseModel):
    items: List[ActionResponse]
    total: int
