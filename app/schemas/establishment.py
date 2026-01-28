from typing import Optional
from pydantic import BaseModel

class EstablishmentBase(BaseModel):
    name: Optional[str] = None
    address: Optional[str] = None
    description: Optional[str] = None
    contact_phone: Optional[str] = None

class EstablishmentCreate(EstablishmentBase):
    name: str
    address: str

class EstablishmentUpdate(EstablishmentBase):
    pass

class EstablishmentOut(EstablishmentBase):
    id: str
    owner_id: str

    class Config:
        from_attributes = True
