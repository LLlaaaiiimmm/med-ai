from enum import Enum
from datetime import datetime
from beanie import Document, Link
from pydantic import Field
from app.models.establishment import Establishment
from app.models.risk import Risk

class AlertStatus(str, Enum):
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    RESOLVED = "resolved"

class Alert(Document):
    establishment: Link[Establishment]
    risk: Link[Risk]
    status: AlertStatus = AlertStatus.OPEN
    severity: int = Field(ge=1, le=5)
    description: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Settings:
        name = "alerts"
