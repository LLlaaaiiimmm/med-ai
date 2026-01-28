from typing import Any, List, Optional
from fastapi import APIRouter, Depends, HTTPException
from app.api import deps
from app.models.user import User
from app.models.action import Action
from app.models.alert import Alert
from pydantic import BaseModel
from datetime import datetime

router = APIRouter()

class ActionOut(BaseModel):
    id: str
    alert_id: str
    description: str
    is_completed: bool
    completed_at: Optional[datetime]
    due_date: Optional[datetime]

@router.get("/{alert_id}", response_model=List[ActionOut])
async def read_actions(
    alert_id: str,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    alert = await Alert.get(alert_id)
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")
    
    actions = await Action.find(Action.alert.id == alert.id).to_list()
    return [
        ActionOut(
            id=str(a.id),
            alert_id=str(a.alert.to_ref().id),
            description=a.description,
            is_completed=a.is_completed,
            completed_at=a.completed_at,
            due_date=a.due_date
        ) for a in actions
    ]

@router.put("/{action_id}", response_model=ActionOut)
async def update_action(
    action_id: str,
    is_completed: bool,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    action = await Action.get(action_id)
    if not action:
        raise HTTPException(status_code=404, detail="Action not found")
    
    action.is_completed = is_completed
    if is_completed:
        action.completed_at = datetime.utcnow()
    else:
        action.completed_at = None
        
    await action.save()
    
    return ActionOut(
        id=str(action.id),
        alert_id=str(action.alert.to_ref().id),
        description=action.description,
        is_completed=action.is_completed,
        completed_at=action.completed_at,
        due_date=action.due_date
    )
