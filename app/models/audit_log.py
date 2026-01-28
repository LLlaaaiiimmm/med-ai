from datetime import datetime
from typing import Any, Dict, Optional
from beanie import Document, Link
from pydantic import Field
from app.models.user import User

class AuditLog(Document):
    user: Optional[Link[User]] = None
    action: str
    target_collection: str
    target_id: str
    details: Dict[str, Any]
    timestamp: datetime = Field(default_factory=datetime.utcnow)

    class Settings:
        name = "audit_logs"
