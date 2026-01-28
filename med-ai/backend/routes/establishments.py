from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from models.establishment import Establishment
from models.user import User

router = APIRouter(prefix="/establishments", tags=["establishments"])

@router.get("/")
async def get_all_establishments(db: Session = Depends(get_db)):
    establishments = db.query(Establishment).all()
    return establishments

@router.get("/{establishment_id}")
async def get_establishment(establishment_id: str, db: Session = Depends(get_db)):
    establishment = db.query(Establishment).filter(Establishment.id == establishment_id).first()
    if not establishment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Establishment not found"
        )
    return establishment

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_establishment(
    name: str,
    address: str,
    phone: str,
    description: str,
    licenses: List[str],
    db: Session = Depends(get_db)
):
    new_establishment = Establishment(
        name=name,
        address=address,
        phone=phone,
        description=description,
        licenses=str(licenses)
    )
    db.add(new_establishment)
    db.commit()
    db.refresh(new_establishment)
    return new_establishment

@router.put("/{establishment_id}")
async def update_establishment(
    establishment_id: str,
    name: str,
    address: str,
    phone: str,
    description: str,
    licenses: List[str],
    db: Session = Depends(get_db)
):
    establishment = db.query(Establishment).filter(Establishment.id == establishment_id).first()
    if not establishment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Establishment not found"
        )
    
    establishment.name = name
    establishment.address = address
    establishment.phone = phone
    establishment.description = description
    establishment.licenses = str(licenses)
    
    db.commit()
    db.refresh(establishment)
    return establishment

@router.delete("/{establishment_id}")
async def delete_establishment(establishment_id: str, db: Session = Depends(get_db)):
    establishment = db.query(Establishment).filter(Establishment.id == establishment_id).first()
    if not establishment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Establishment not found"
        )
    
    db.delete(establishment)
    db.commit()
    return {"message": "Establishment deleted"}