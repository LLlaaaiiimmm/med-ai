from typing import Optional, List
from beanie import Document, Link
from pydantic import Field
from app.models.user import User

class Establishment(Document):
    name: str
    address: str
    owner: Link[User]
    description: Optional[str] = None
    contact_phone: Optional[str] = None

    class Settings:
        name = "establishments"
