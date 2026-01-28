from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from app.api import deps
from app.models.user import User, UserRole
from app.schemas.user import UserOut, UserUpdate
from app.core import security

router = APIRouter()

@router.get("/{id}", response_model=UserOut)
async def read_user_by_id(
    id: str,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    user = await User.get(id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if user.id != current_user.id and current_user.role != UserRole.SUPPORT:
        raise HTTPException(status_code=400, detail="Not enough permissions")
    return user

@router.put("/{id}", response_model=UserOut)
async def update_user(
    *,
    id: str,
    user_in: UserUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    user = await User.get(id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if user.id != current_user.id and current_user.role != UserRole.SUPPORT:
        raise HTTPException(status_code=400, detail="Not enough permissions")
    
    update_data = user_in.model_dump(exclude_unset=True)
    if "password" in update_data:
        user.hashed_password = security.get_password_hash(update_data["password"])
        del update_data["password"]
    
    for field, value in update_data.items():
        setattr(user, field, value)
    
    await user.save()
    return user
