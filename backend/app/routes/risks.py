from fastapi import APIRouter, HTTPException, status, Depends
from typing import Optional
from app.schemas.risk import RiskResponse, RiskListResponse, RiskCreate, RiskUpdate
from app.middleware.auth import get_current_active_user
from app.models.user import User
from app.models.risk import Risk
from app.utils.constants import RiskCategory, Severity
from bson import ObjectId

router = APIRouter(prefix="/risks", tags=["Risks"])


@router.get("/", response_model=RiskListResponse)
async def get_all_risks(
    category: Optional[RiskCategory] = None,
    severity: Optional[Severity] = None,
    current_user: User = Depends(get_current_active_user)
):
    query = {}
    if category:
        query['category'] = category
    if severity:
        query['severity'] = severity
    
    if query:
        risks = await Risk.find(query).to_list()
    else:
        risks = await Risk.find_all().to_list()
    
    items = [
        RiskResponse(
            id=str(r.id),
            category=r.category,
            name=r.name,
            description=r.description,
            severity=r.severity,
            icon=r.icon,
            color=r.color,
            mitigation_steps=r.mitigation_steps,
            created_at=r.created_at
        )
        for r in risks
    ]
    
    return RiskListResponse(items=items, total=len(items))


@router.post("/", response_model=RiskResponse, status_code=status.HTTP_201_CREATED)
async def create_risk(
    risk_data: RiskCreate,
    current_user: User = Depends(get_current_active_user)
):
    if current_user.role not in ["admin", "support"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admins can create risks"
        )
    
    risk = Risk(
        category=risk_data.category,
        name=risk_data.name,
        description=risk_data.description,
        severity=risk_data.severity,
        icon=risk_data.icon,
        color=risk_data.color,
        mitigation_steps=risk_data.mitigation_steps
    )
    
    await risk.insert()
    
    return RiskResponse(
        id=str(risk.id),
        category=risk.category,
        name=risk.name,
        description=risk.description,
        severity=risk.severity,
        icon=risk.icon,
        color=risk.color,
        mitigation_steps=risk.mitigation_steps,
        created_at=risk.created_at
    )


@router.get("/{risk_id}", response_model=RiskResponse)
async def get_risk(
    risk_id: str,
    current_user: User = Depends(get_current_active_user)
):
    risk = await Risk.get(ObjectId(risk_id))
    
    if not risk:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Risk not found"
        )
    
    return RiskResponse(
        id=str(risk.id),
        category=risk.category,
        name=risk.name,
        description=risk.description,
        severity=risk.severity,
        icon=risk.icon,
        color=risk.color,
        mitigation_steps=risk.mitigation_steps,
        created_at=risk.created_at
    )


@router.put("/{risk_id}", response_model=RiskResponse)
async def update_risk(
    risk_id: str,
    risk_update: RiskUpdate,
    current_user: User = Depends(get_current_active_user)
):
    if current_user.role not in ["admin", "support"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admins can update risks"
        )
    
    risk = await Risk.get(ObjectId(risk_id))
    
    if not risk:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Risk not found"
        )
    
    if risk_update.category is not None:
        risk.category = risk_update.category
    if risk_update.name is not None:
        risk.name = risk_update.name
    if risk_update.description is not None:
        risk.description = risk_update.description
    if risk_update.severity is not None:
        risk.severity = risk_update.severity
    if risk_update.icon is not None:
        risk.icon = risk_update.icon
    if risk_update.color is not None:
        risk.color = risk_update.color
    if risk_update.mitigation_steps is not None:
        risk.mitigation_steps = risk_update.mitigation_steps
    
    await risk.save()
    
    return RiskResponse(
        id=str(risk.id),
        category=risk.category,
        name=risk.name,
        description=risk.description,
        severity=risk.severity,
        icon=risk.icon,
        color=risk.color,
        mitigation_steps=risk.mitigation_steps,
        created_at=risk.created_at
    )


@router.delete("/{risk_id}", status_code=status.HTTP_200_OK)
async def delete_risk(
    risk_id: str,
    current_user: User = Depends(get_current_active_user)
):
    if current_user.role not in ["admin", "support"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admins can delete risks"
        )
    
    risk = await Risk.get(ObjectId(risk_id))
    
    if not risk:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Risk not found"
        )
    
    await risk.delete()
    return {"message": "Risk deleted successfully"}
