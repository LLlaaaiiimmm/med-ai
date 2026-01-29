from fastapi import APIRouter, HTTPException, status, Depends
from app.schemas.dashboard import DashboardResponse, RiskSummary
from app.schemas.alert import AlertResponse, CommentSchema
from app.schemas.action import ActionResponse
from app.middleware.auth import get_current_active_user
from app.models.user import User
from app.models.establishment import Establishment
from app.models.alert import Alert
from app.models.action import Action
from app.models.risk import Risk
from app.utils.constants import AlertStatus, ActionStatus
from app.services.risk_analysis_service import RiskAnalysisService
from bson import ObjectId
from typing import Dict

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


@router.get("/establishment/{establishment_id}", response_model=DashboardResponse)
async def get_establishment_dashboard(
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
            detail="Not authorized to access this dashboard"
        )
    
    alerts = await Alert.find(
        Alert.establishment_id == ObjectId(establishment_id)
    ).to_list()
    
    active_alerts = [a for a in alerts if a.status == AlertStatus.ACTIVE]
    completed_alerts = [a for a in alerts if a.status == AlertStatus.COMPLETED]
    
    recent_alerts = sorted(alerts, key=lambda x: x.created_at, reverse=True)[:5]
    
    all_actions = []
    for alert in alerts:
        actions = await Action.find(Action.alert_id == alert.id).to_list()
        all_actions.extend(actions)
    
    pending_actions = [a for a in all_actions if a.status == ActionStatus.PENDING]
    in_progress_actions = [a for a in all_actions if a.status == ActionStatus.IN_PROGRESS]
    completed_actions = [a for a in all_actions if a.status == ActionStatus.COMPLETED]
    
    pending_actions_sorted = sorted(pending_actions, key=lambda x: x.deadline or x.created_at)[:5]
    
    risk_breakdown: Dict[str, Dict[str, int]] = {}
    for alert in active_alerts:
        risk = await Risk.get(alert.risk_id)
        if risk:
            category = risk.category.value
            if category not in risk_breakdown:
                risk_breakdown[category] = {
                    'critical': 0,
                    'high': 0,
                    'medium': 0,
                    'low': 0
                }
            severity = risk.severity.value
            risk_breakdown[category][severity] += 1
    
    risk_summary = [
        RiskSummary(
            category=category,
            count=sum(data.values()),
            severity_breakdown=data
        )
        for category, data in risk_breakdown.items()
    ]
    
    analysis = await RiskAnalysisService.analyze_establishment_risks(establishment_id)
    expiring_licenses_count = analysis.get('expiring_licenses_count', 0)
    
    return DashboardResponse(
        establishment_id=establishment_id,
        establishment_name=establishment.name,
        active_alerts_count=len(active_alerts),
        completed_alerts_count=len(completed_alerts),
        pending_actions_count=len(pending_actions),
        in_progress_actions_count=len(in_progress_actions),
        completed_actions_count=len(completed_actions),
        recent_alerts=[
            AlertResponse(
                id=str(a.id),
                establishment_id=str(a.establishment_id),
                risk_id=str(a.risk_id),
                title=a.title,
                description=a.description,
                status=a.status,
                priority=a.priority,
                is_read=a.is_read,
                created_at=a.created_at,
                due_date=a.due_date,
                completed_at=a.completed_at,
                notes=a.notes,
                comments=[CommentSchema(
                    user_id=str(c.user_id),
                    text=c.text,
                    created_at=c.created_at
                ) for c in a.comments]
            )
            for a in recent_alerts
        ],
        pending_actions=[
            ActionResponse(
                id=str(a.id),
                alert_id=str(a.alert_id),
                title=a.title,
                description=a.description,
                status=a.status,
                priority=a.priority,
                deadline=a.deadline,
                completed_at=a.completed_at,
                created_at=a.created_at,
                updated_at=a.updated_at,
                assigned_to=a.assigned_to,
                notes=a.notes
            )
            for a in pending_actions_sorted
        ],
        risk_summary=risk_summary,
        expiring_licenses_count=expiring_licenses_count
    )
