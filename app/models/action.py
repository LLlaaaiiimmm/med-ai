from datetime import datetime
from typing import Optional
from beanie import Document, Link
from pydantic import Field
from app.models.alert import Alert

class Action(Document):
    alert: Link[Alert]
    description: str
    is_completed: bool = False
    completed_at: Optional[datetime] = None
    due_date: Optional[datetime] = None

    class Settings:
        name = "actions"
