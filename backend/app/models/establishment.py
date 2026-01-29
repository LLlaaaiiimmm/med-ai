from beanie import Document, Link
from pydantic import Field, EmailStr
from datetime import datetime, date
from typing import Optional, List
from bson import ObjectId
from app.utils.constants import EstablishmentType, EstablishmentStatus, LicenseStatus


class License(Document):
    license_type: str
    license_number: str
    issued_date: date
    expiry_date: date
    status: LicenseStatus = LicenseStatus.VALID
    document_url: Optional[str] = None


class Establishment(Document):
    owner_id: ObjectId = Field(..., index=True)
    name: str
    type: EstablishmentType
    address: str
    city: str
    region: str
    phone: str
    email: Optional[EmailStr] = None
    licenses: List[License] = Field(default_factory=list)
    employee_count: int = 0
    status: EstablishmentStatus = EstablishmentStatus.ACTIVE
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    class Settings:
        name = "establishments"
        indexes = [
            "owner_id",
        ]
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Golden Lounge",
                "type": "lounge_bar",
                "address": "123 Main Street",
                "city": "Moscow",
                "region": "Moscow Region",
                "phone": "+79001234567",
                "email": "info@goldenlounge.com",
                "employee_count": 15,
                "status": "active"
            }
        }
