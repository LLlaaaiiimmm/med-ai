from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List
from app.utils.constants import RiskCategory, Severity


class RiskCreate(BaseModel):
    category: RiskCategory
    name: str = Field(..., min_length=2)
    description: str = Field(..., min_length=10)
    severity: Severity
    icon: Optional[str] = None
    color: str
    mitigation_steps: Optional[str] = None


class RiskUpdate(BaseModel):
    category: Optional[RiskCategory] = None
    name: Optional[str] = Field(None, min_length=2)
    description: Optional[str] = Field(None, min_length=10)
    severity: Optional[Severity] = None
    icon: Optional[str] = None
    color: Optional[str] = None
    mitigation_steps: Optional[str] = None


class RiskResponse(BaseModel):
    id: str
    category: RiskCategory
    name: str
    description: str
    severity: Severity
    icon: Optional[str] = None
    color: str
    mitigation_steps: Optional[str] = None
    created_at: datetime
    
    class Config:
        from_attributes = True


class RiskListResponse(BaseModel):
    items: List[RiskResponse]
    total: int
