from beanie import Document
from pydantic import Field
from datetime import datetime
from typing import Optional
from app.utils.constants import RiskCategory, Severity


class Risk(Document):
    category: RiskCategory
    name: str
    description: str
    severity: Severity
    icon: Optional[str] = None
    color: str
    mitigation_steps: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    class Settings:
        name = "risks"
        indexes = [
            "category",
            "severity"
        ]
    
    class Config:
        json_schema_extra = {
            "example": {
                "category": "regulatory",
                "name": "Smoking Ban Violation",
                "description": "Risk of violating smoking regulations in public spaces",
                "severity": "critical",
                "icon": "warning",
                "color": "#DC2626",
                "mitigation_steps": "Ensure proper ventilation and designated smoking areas"
            }
        }
