from pydantic import BaseModel
from typing import List, Dict
from app.schemas.alert import AlertResponse
from app.schemas.action import ActionResponse


class RiskSummary(BaseModel):
    category: str
    count: int
    severity_breakdown: Dict[str, int]


class DashboardResponse(BaseModel):
    establishment_id: str
    establishment_name: str
    active_alerts_count: int
    completed_alerts_count: int
    pending_actions_count: int
    in_progress_actions_count: int
    completed_actions_count: int
    recent_alerts: List[AlertResponse]
    pending_actions: List[ActionResponse]
    risk_summary: List[RiskSummary]
    expiring_licenses_count: int
