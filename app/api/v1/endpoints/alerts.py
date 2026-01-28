from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from app.api import deps
from app.models.user import User
from app.models.alert import Alert, AlertStatus
from app.models.establishment import Establishment
from app.models.risk import Risk
from pydantic import BaseModel
from datetime import datetime

router = APIRouter()

class AlertOut(BaseModel):
    id: str
    establishment_id: str
    risk_id: str
    status: str
    severity: int
    description: str
    created_at: datetime

class AlertCreate(BaseModel):
    risk_id: str
    severity: int
    description: str

@router.get("/{establishment_id}", response_model=List[AlertOut])
async def read_alerts(
    establishment_id: str,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    establishment = await Establishment.get(establishment_id)
    if not establishment:
        raise HTTPException(status_code=404, detail="Establishment not found")
    
    # Check ownership
    if str(establishment.owner.to_ref().id) != str(current_user.id) and current_user.role != "support":
         raise HTTPException(status_code=403, detail="Not enough permissions")

    alerts = await Alert.find(Alert.establishment.id == establishment.id).to_list()
    return [
        AlertOut(
            id=str(a.id),
            establishment_id=str(a.establishment.to_ref().id),
            risk_id=str(a.risk.to_ref().id),
            status=a.status,
            severity=a.severity,
            description=a.description,
            created_at=a.created_at
        ) for a in alerts
    ]

@router.post("/{establishment_id}", response_model=AlertOut)
async def create_alert(
    establishment_id: str,
    alert_in: AlertCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    establishment = await Establishment.get(establishment_id)
    if not establishment:
        raise HTTPException(status_code=404, detail="Establishment not found")
    
    risk = await Risk.get(alert_in.risk_id)
    if not risk:
        raise HTTPException(status_code=404, detail="Risk not found")

    alert = Alert(
        establishment=establishment,
        risk=risk,
        severity=alert_in.severity,
        description=alert_in.description
    )
    await alert.insert()
    
    return AlertOut(
        id=str(alert.id),
        establishment_id=str(establishment.id),
        risk_id=str(risk.id),
        status=alert.status,
        severity=alert.severity,
        description=alert.description,
        created_at=alert.created_at
    )
