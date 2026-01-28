from typing import Any, List
import json
from fastapi import APIRouter, Depends
from app.api import deps
from app.models.user import User, UserRole
from app.models.risk import Risk
from pydantic import BaseModel
from app.utils.redis import get_cache, set_cache

router = APIRouter()

class RiskOut(BaseModel):
    id: str
    name: str
    category: str
    description: str
    impact_level: int

class RiskCreate(BaseModel):
    name: str
    category: str
    description: str
    impact_level: int

@router.get("/", response_model=List[RiskOut])
async def read_risks(
    current_user: User = Depends(deps.get_current_user),
    skip: int = 0,
    limit: int = 100,
) -> Any:
    cache_key = f"risks_{skip}_{limit}"
    cached_risks = await get_cache(cache_key)
    if cached_risks:
        return json.loads(cached_risks)

    risks = await Risk.find_all(skip=skip, limit=limit).to_list()
    result = [
        RiskOut(
            id=str(r.id),
            name=r.name,
            category=r.category,
            description=r.description,
            impact_level=r.impact_level
        ) for r in risks
    ]
    
    await set_cache(cache_key, json.dumps([r.model_dump() for r in result]))
    return result

# Admin only endpoint to seed risks
@router.post("/", response_model=RiskOut, dependencies=[Depends(deps.check_role([UserRole.SUPPORT]))])
async def create_risk(
    risk_in: RiskCreate
) -> Any:
    risk = Risk(
        name=risk_in.name,
        category=risk_in.category,
        description=risk_in.description,
        impact_level=risk_in.impact_level
    )
    await risk.insert()
    return RiskOut(
        id=str(risk.id),
        name=risk.name,
        category=risk.category,
        description=risk.description,
        impact_level=risk.impact_level
    )
