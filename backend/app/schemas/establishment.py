from pydantic import BaseModel, EmailStr, Field
from datetime import datetime, date
from typing import Optional, List
from app.utils.constants import EstablishmentType, EstablishmentStatus, LicenseStatus


class LicenseSchema(BaseModel):
    license_type: str
    license_number: str
    issued_date: date
    expiry_date: date
    status: LicenseStatus = LicenseStatus.VALID
    document_url: Optional[str] = None


class EstablishmentCreate(BaseModel):
    name: str = Field(..., min_length=2)
    type: EstablishmentType
    address: str = Field(..., min_length=5)
    city: str = Field(..., min_length=2)
    region: str = Field(..., min_length=2)
    phone: str
    email: Optional[EmailStr] = None
    employee_count: int = Field(default=0, ge=0)


class EstablishmentUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=2)
    type: Optional[EstablishmentType] = None
    address: Optional[str] = Field(None, min_length=5)
    city: Optional[str] = Field(None, min_length=2)
    region: Optional[str] = Field(None, min_length=2)
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    employee_count: Optional[int] = Field(None, ge=0)
    licenses: Optional[List[LicenseSchema]] = None
    status: Optional[EstablishmentStatus] = None


class EstablishmentResponse(BaseModel):
    id: str
    owner_id: str
    name: str
    type: EstablishmentType
    address: str
    city: str
    region: str
    phone: str
    email: Optional[EmailStr] = None
    licenses: List[LicenseSchema] = []
    employee_count: int
    status: EstablishmentStatus
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class EstablishmentListResponse(BaseModel):
    items: List[EstablishmentResponse]
    total: int
    page: int
    page_size: int
    total_pages: int
