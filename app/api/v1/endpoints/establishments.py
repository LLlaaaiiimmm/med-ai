from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from app.api import deps
from app.models.user import User, UserRole
from app.models.establishment import Establishment
from app.schemas.establishment import EstablishmentCreate, EstablishmentUpdate, EstablishmentOut

router = APIRouter()

@router.get("/", response_model=List[EstablishmentOut])
async def read_establishments(
    current_user: User = Depends(deps.get_current_user),
    skip: int = 0,
    limit: int = 100,
) -> Any:
    if current_user.role == UserRole.SUPPORT:
        establishments = await Establishment.find_all(skip=skip, limit=limit).to_list()
    else:
        establishments = await Establishment.find(
            Establishment.owner.id == current_user.id,
            skip=skip,
            limit=limit
        ).to_list()
    
    return [
        EstablishmentOut(
            id=str(e.id),
            name=e.name,
            address=e.address,
            description=e.description,
            contact_phone=e.contact_phone,
            owner_id=str(e.owner.to_ref().id)
        ) for e in establishments
    ]

@router.post("/", response_model=EstablishmentOut)
async def create_establishment(
    *,
    current_user: User = Depends(deps.get_current_user),
    establishment_in: EstablishmentCreate
) -> Any:
    establishment = Establishment(
        **establishment_in.model_dump(),
        owner=current_user
    )
    await establishment.insert()
    return EstablishmentOut(
        id=str(establishment.id),
        **establishment.model_dump(),
        owner_id=str(current_user.id)
    )

@router.put("/{id}", response_model=EstablishmentOut)
async def update_establishment(
    *,
    current_user: User = Depends(deps.get_current_user),
    id: str,
    establishment_in: EstablishmentUpdate
) -> Any:
    establishment = await Establishment.get(id)
    if not establishment:
        raise HTTPException(status_code=404, detail="Establishment not found")
    if establishment.owner.to_ref().id != current_user.id and current_user.role != UserRole.SUPPORT:
        raise HTTPException(status_code=400, detail="Not enough permissions")
    
    update_data = establishment_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(establishment, field, value)
    await establishment.save()
    
    return EstablishmentOut(
        id=str(establishment.id),
        **establishment.model_dump(),
        owner_id=str(establishment.owner.to_ref().id)
    )
