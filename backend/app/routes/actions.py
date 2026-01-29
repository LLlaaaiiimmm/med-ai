from fastapi import APIRouter, HTTPException, status, Depends
from app.schemas.action import (
    ActionCreate,
    ActionUpdate,
    ActionStatusUpdate,
    ActionResponse,
    ActionListResponse
)
from app.middleware.auth import get_current_active_user
from app.models.user import User
from app.models.action import Action
from app.models.alert import Alert
from app.models.establishment import Establishment
from app.utils.constants import ActionStatus
from bson import ObjectId
from datetime import datetime

router = APIRouter(prefix="/actions", tags=["Actions"])


@router.get("/alert/{alert_id}", response_model=ActionListResponse)
async def get_alert_actions(
    alert_id: str,
    current_user: User = Depends(get_current_active_user)
):
    alert = await Alert.get(ObjectId(alert_id))
    
    if not alert:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Alert not found"
        )
    
    establishment = await Establishment.get(alert.establishment_id)
    if not establishment or establishment.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access these actions"
        )
    
    actions = await Action.find(Action.alert_id == ObjectId(alert_id)).sort("-created_at").to_list()
    
    items = [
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
        for a in actions
    ]
    
    return ActionListResponse(items=items, total=len(items))


@router.post("/", response_model=ActionResponse, status_code=status.HTTP_201_CREATED)
async def create_action(
    action_data: ActionCreate,
    current_user: User = Depends(get_current_active_user)
):
    alert = await Alert.get(ObjectId(action_data.alert_id))
    
    if not alert:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Alert not found"
        )
    
    establishment = await Establishment.get(alert.establishment_id)
    if not establishment or establishment.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to create actions for this alert"
        )
    
    action = Action(
        alert_id=ObjectId(action_data.alert_id),
        title=action_data.title,
        description=action_data.description,
        priority=action_data.priority,
        deadline=action_data.deadline,
        assigned_to=action_data.assigned_to,
        notes=action_data.notes
    )
    
    await action.insert()
    
    return ActionResponse(
        id=str(action.id),
        alert_id=str(action.alert_id),
        title=action.title,
        description=action.description,
        status=action.status,
        priority=action.priority,
        deadline=action.deadline,
        completed_at=action.completed_at,
        created_at=action.created_at,
        updated_at=action.updated_at,
        assigned_to=action.assigned_to,
        notes=action.notes
    )


@router.get("/{action_id}", response_model=ActionResponse)
async def get_action(
    action_id: str,
    current_user: User = Depends(get_current_active_user)
):
    action = await Action.get(ObjectId(action_id))
    
    if not action:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Action not found"
        )
    
    alert = await Alert.get(action.alert_id)
    establishment = await Establishment.get(alert.establishment_id)
    
    if not establishment or establishment.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this action"
        )
    
    return ActionResponse(
        id=str(action.id),
        alert_id=str(action.alert_id),
        title=action.title,
        description=action.description,
        status=action.status,
        priority=action.priority,
        deadline=action.deadline,
        completed_at=action.completed_at,
        created_at=action.created_at,
        updated_at=action.updated_at,
        assigned_to=action.assigned_to,
        notes=action.notes
    )


@router.put("/{action_id}/status", response_model=ActionResponse)
async def update_action_status(
    action_id: str,
    status_update: ActionStatusUpdate,
    current_user: User = Depends(get_current_active_user)
):
    action = await Action.get(ObjectId(action_id))
    
    if not action:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Action not found"
        )
    
    alert = await Alert.get(action.alert_id)
    establishment = await Establishment.get(alert.establishment_id)
    
    if not establishment or establishment.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this action"
        )
    
    action.status = status_update.status
    if status_update.status == ActionStatus.COMPLETED:
        action.completed_at = datetime.utcnow()
    action.updated_at = datetime.utcnow()
    
    await action.save()
    
    return ActionResponse(
        id=str(action.id),
        alert_id=str(action.alert_id),
        title=action.title,
        description=action.description,
        status=action.status,
        priority=action.priority,
        deadline=action.deadline,
        completed_at=action.completed_at,
        created_at=action.created_at,
        updated_at=action.updated_at,
        assigned_to=action.assigned_to,
        notes=action.notes
    )


@router.put("/{action_id}", response_model=ActionResponse)
async def update_action(
    action_id: str,
    action_update: ActionUpdate,
    current_user: User = Depends(get_current_active_user)
):
    action = await Action.get(ObjectId(action_id))
    
    if not action:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Action not found"
        )
    
    alert = await Alert.get(action.alert_id)
    establishment = await Establishment.get(alert.establishment_id)
    
    if not establishment or establishment.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this action"
        )
    
    if action_update.title is not None:
        action.title = action_update.title
    if action_update.description is not None:
        action.description = action_update.description
    if action_update.priority is not None:
        action.priority = action_update.priority
    if action_update.deadline is not None:
        action.deadline = action_update.deadline
    if action_update.assigned_to is not None:
        action.assigned_to = action_update.assigned_to
    if action_update.notes is not None:
        action.notes = action_update.notes
    
    action.updated_at = datetime.utcnow()
    await action.save()
    
    return ActionResponse(
        id=str(action.id),
        alert_id=str(action.alert_id),
        title=action.title,
        description=action.description,
        status=action.status,
        priority=action.priority,
        deadline=action.deadline,
        completed_at=action.completed_at,
        created_at=action.created_at,
        updated_at=action.updated_at,
        assigned_to=action.assigned_to,
        notes=action.notes
    )


@router.delete("/{action_id}", status_code=status.HTTP_200_OK)
async def delete_action(
    action_id: str,
    current_user: User = Depends(get_current_active_user)
):
    action = await Action.get(ObjectId(action_id))
    
    if not action:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Action not found"
        )
    
    alert = await Alert.get(action.alert_id)
    establishment = await Establishment.get(alert.establishment_id)
    
    if not establishment or establishment.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete this action"
        )
    
    await action.delete()
    return {"message": "Action deleted successfully"}
