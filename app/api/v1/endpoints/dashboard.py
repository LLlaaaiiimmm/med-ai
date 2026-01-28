from typing import Any, Dict
from fastapi import APIRouter, Depends, HTTPException
from app.api import deps
from app.models.user import User
from app.models.alert import Alert, AlertStatus
from app.models.establishment import Establishment
from pydantic import BaseModel

router = APIRouter()

class DashboardSummary(BaseModel):
    total_alerts: int
    open_alerts: int
    resolved_alerts: int
    risk_level: str

@router.get("/{establishment_id}", response_model=DashboardSummary)
async def get_dashboard_summary(
    establishment_id: str,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    establishment = await Establishment.get(establishment_id)
    if not establishment:
        raise HTTPException(status_code=404, detail="Establishment not found")
    
    # Check ownership
    if str(establishment.owner.to_ref().id) != str(current_user.id) and current_user.role != "support":
         raise HTTPException(status_code=403, detail="Not enough permissions")

    total_alerts = await Alert.find(Alert.establishment.id == establishment.id).count()
    open_alerts = await Alert.find(
        Alert.establishment.id == establishment.id,
        Alert.status == AlertStatus.OPEN
    ).count()
    resolved_alerts = await Alert.find(
        Alert.establishment.id == establishment.id,
        Alert.status == AlertStatus.RESOLVED
    ).count()

    # Simple logic for risk level
    if open_alerts == 0:
        risk_level = "Low"
    elif open_alerts < 3:
        risk_level = "Medium"
    else:
        risk_level = "High"

    return DashboardSummary(
        total_alerts=total_alerts,
        open_alerts=open_alerts,
        resolved_alerts=resolved_alerts,
        risk_level=risk_level
    )
