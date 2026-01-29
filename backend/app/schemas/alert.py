from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List
from app.utils.constants import AlertStatus, Priority


class CommentSchema(BaseModel):
    user_id: str
    text: str
    created_at: datetime


class CommentCreate(BaseModel):
    text: str = Field(..., min_length=1)


class AlertCreate(BaseModel):
    risk_id: str
    title: str = Field(..., min_length=2)
    description: str = Field(..., min_length=10)
    priority: Priority = Priority.MEDIUM
    due_date: Optional[datetime] = None
    notes: Optional[str] = None


class AlertUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=2)
    description: Optional[str] = Field(None, min_length=10)
    priority: Optional[Priority] = None
    due_date: Optional[datetime] = None
    notes: Optional[str] = None


class AlertStatusUpdate(BaseModel):
    status: AlertStatus


class AlertReadUpdate(BaseModel):
    is_read: bool = True


class AlertResponse(BaseModel):
    id: str
    establishment_id: str
    risk_id: str
    title: str
    description: str
    status: AlertStatus
    priority: Priority
    is_read: bool
    created_at: datetime
    due_date: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    notes: Optional[str] = None
    comments: List[CommentSchema] = []
    
    class Config:
        from_attributes = True


class AlertListResponse(BaseModel):
    items: List[AlertResponse]
    total: int
    page: int
    page_size: int
    total_pages: int


class AlertWithRiskResponse(AlertResponse):
    risk_name: Optional[str] = None
    risk_category: Optional[str] = None
    risk_severity: Optional[str] = None
