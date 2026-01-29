from fastapi import APIRouter, HTTPException, status, Depends, Query
from typing import List
from app.schemas.establishment import (
    EstablishmentCreate,
    EstablishmentUpdate,
    EstablishmentResponse,
    EstablishmentListResponse
)
from app.middleware.auth import get_current_active_user
from app.models.user import User
from app.models.establishment import Establishment
from bson import ObjectId
from datetime import datetime
import math

router = APIRouter(prefix="/establishments", tags=["Establishments"])


@router.get("/", response_model=EstablishmentListResponse)
async def get_user_establishments(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    current_user: User = Depends(get_current_active_user)
):
    skip = (page - 1) * page_size
    
    establishments = await Establishment.find(
        Establishment.owner_id == current_user.id
    ).skip(skip).limit(page_size).to_list()
    
    total = await Establishment.find(
        Establishment.owner_id == current_user.id
    ).count()
    
    total_pages = math.ceil(total / page_size)
    
    items = [
        EstablishmentResponse(
            id=str(e.id),
            owner_id=str(e.owner_id),
            name=e.name,
            type=e.type,
            address=e.address,
            city=e.city,
            region=e.region,
            phone=e.phone,
            email=e.email,
            licenses=e.licenses,
            employee_count=e.employee_count,
            status=e.status,
            created_at=e.created_at,
            updated_at=e.updated_at
        )
        for e in establishments
    ]
    
    return EstablishmentListResponse(
        items=items,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages
    )


@router.post("/", response_model=EstablishmentResponse, status_code=status.HTTP_201_CREATED)
async def create_establishment(
    establishment_data: EstablishmentCreate,
    current_user: User = Depends(get_current_active_user)
):
    establishment = Establishment(
        owner_id=current_user.id,
        name=establishment_data.name,
        type=establishment_data.type,
        address=establishment_data.address,
        city=establishment_data.city,
        region=establishment_data.region,
        phone=establishment_data.phone,
        email=establishment_data.email,
        employee_count=establishment_data.employee_count
    )
    
    await establishment.insert()
    
    return EstablishmentResponse(
        id=str(establishment.id),
        owner_id=str(establishment.owner_id),
        name=establishment.name,
        type=establishment.type,
        address=establishment.address,
        city=establishment.city,
        region=establishment.region,
        phone=establishment.phone,
        email=establishment.email,
        licenses=establishment.licenses,
        employee_count=establishment.employee_count,
        status=establishment.status,
        created_at=establishment.created_at,
        updated_at=establishment.updated_at
    )


@router.get("/{establishment_id}", response_model=EstablishmentResponse)
async def get_establishment(
    establishment_id: str,
    current_user: User = Depends(get_current_active_user)
):
    establishment = await Establishment.get(ObjectId(establishment_id))
    
    if not establishment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Establishment not found"
        )
    
    if establishment.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this establishment"
        )
    
    return EstablishmentResponse(
        id=str(establishment.id),
        owner_id=str(establishment.owner_id),
        name=establishment.name,
        type=establishment.type,
        address=establishment.address,
        city=establishment.city,
        region=establishment.region,
        phone=establishment.phone,
        email=establishment.email,
        licenses=establishment.licenses,
        employee_count=establishment.employee_count,
        status=establishment.status,
        created_at=establishment.created_at,
        updated_at=establishment.updated_at
    )


@router.put("/{establishment_id}", response_model=EstablishmentResponse)
async def update_establishment(
    establishment_id: str,
    establishment_update: EstablishmentUpdate,
    current_user: User = Depends(get_current_active_user)
):
    establishment = await Establishment.get(ObjectId(establishment_id))
    
    if not establishment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Establishment not found"
        )
    
    if establishment.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this establishment"
        )
    
    if establishment_update.name is not None:
        establishment.name = establishment_update.name
    if establishment_update.type is not None:
        establishment.type = establishment_update.type
    if establishment_update.address is not None:
        establishment.address = establishment_update.address
    if establishment_update.city is not None:
        establishment.city = establishment_update.city
    if establishment_update.region is not None:
        establishment.region = establishment_update.region
    if establishment_update.phone is not None:
        establishment.phone = establishment_update.phone
    if establishment_update.email is not None:
        establishment.email = establishment_update.email
    if establishment_update.employee_count is not None:
        establishment.employee_count = establishment_update.employee_count
    if establishment_update.licenses is not None:
        establishment.licenses = establishment_update.licenses
    if establishment_update.status is not None:
        establishment.status = establishment_update.status
    
    establishment.updated_at = datetime.utcnow()
    await establishment.save()
    
    return EstablishmentResponse(
        id=str(establishment.id),
        owner_id=str(establishment.owner_id),
        name=establishment.name,
        type=establishment.type,
        address=establishment.address,
        city=establishment.city,
        region=establishment.region,
        phone=establishment.phone,
        email=establishment.email,
        licenses=establishment.licenses,
        employee_count=establishment.employee_count,
        status=establishment.status,
        created_at=establishment.created_at,
        updated_at=establishment.updated_at
    )


@router.delete("/{establishment_id}", status_code=status.HTTP_200_OK)
async def delete_establishment(
    establishment_id: str,
    current_user: User = Depends(get_current_active_user)
):
    establishment = await Establishment.get(ObjectId(establishment_id))
    
    if not establishment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Establishment not found"
        )
    
    if establishment.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete this establishment"
        )
    
    await establishment.delete()
    return {"message": "Establishment deleted successfully"}
