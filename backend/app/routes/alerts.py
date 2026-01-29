from fastapi import APIRouter, HTTPException, status, Depends, Query
from typing import Optional
from app.schemas.alert import (
    AlertCreate,
    AlertUpdate,
    AlertStatusUpdate,
    AlertReadUpdate,
    AlertResponse,
    AlertListResponse,
    CommentCreate,
    CommentSchema
)
from app.middleware.auth import get_current_active_user
from app.models.user import User
from app.models.alert import Alert, Comment
from app.models.establishment import Establishment
from app.models.risk import Risk
from app.utils.constants import AlertStatus
from bson import ObjectId
from datetime import datetime
import math

router = APIRouter(prefix="/alerts", tags=["Alerts"])


@router.get("/establishment/{establishment_id}", response_model=AlertListResponse)
async def get_establishment_alerts(
    establishment_id: str,
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    status_filter: Optional[AlertStatus] = None,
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
            detail="Not authorized to access these alerts"
        )
    
    skip = (page - 1) * page_size
    
    query = {"establishment_id": ObjectId(establishment_id)}
    if status_filter:
        query["status"] = status_filter
    
    alerts = await Alert.find(query).skip(skip).limit(page_size).sort("-created_at").to_list()
    total = await Alert.find(query).count()
    
    total_pages = math.ceil(total / page_size)
    
    items = [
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
        for a in alerts
    ]
    
    return AlertListResponse(
        items=items,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages
    )


@router.post("/establishment/{establishment_id}", response_model=AlertResponse, status_code=status.HTTP_201_CREATED)
async def create_alert(
    establishment_id: str,
    alert_data: AlertCreate,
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
            detail="Not authorized to create alerts for this establishment"
        )
    
    risk = await Risk.get(ObjectId(alert_data.risk_id))
    if not risk:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Risk not found"
        )
    
    alert = Alert(
        establishment_id=ObjectId(establishment_id),
        risk_id=ObjectId(alert_data.risk_id),
        title=alert_data.title,
        description=alert_data.description,
        priority=alert_data.priority,
        due_date=alert_data.due_date,
        notes=alert_data.notes
    )
    
    await alert.insert()
    
    return AlertResponse(
        id=str(alert.id),
        establishment_id=str(alert.establishment_id),
        risk_id=str(alert.risk_id),
        title=alert.title,
        description=alert.description,
        status=alert.status,
        priority=alert.priority,
        is_read=alert.is_read,
        created_at=alert.created_at,
        due_date=alert.due_date,
        completed_at=alert.completed_at,
        notes=alert.notes,
        comments=[]
    )


@router.get("/{alert_id}", response_model=AlertResponse)
async def get_alert(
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
            detail="Not authorized to access this alert"
        )
    
    return AlertResponse(
        id=str(alert.id),
        establishment_id=str(alert.establishment_id),
        risk_id=str(alert.risk_id),
        title=alert.title,
        description=alert.description,
        status=alert.status,
        priority=alert.priority,
        is_read=alert.is_read,
        created_at=alert.created_at,
        due_date=alert.due_date,
        completed_at=alert.completed_at,
        notes=alert.notes,
        comments=[CommentSchema(
            user_id=str(c.user_id),
            text=c.text,
            created_at=c.created_at
        ) for c in alert.comments]
    )


@router.put("/{alert_id}/status", response_model=AlertResponse)
async def update_alert_status(
    alert_id: str,
    status_update: AlertStatusUpdate,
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
            detail="Not authorized to update this alert"
        )
    
    alert.status = status_update.status
    if status_update.status == AlertStatus.COMPLETED:
        alert.completed_at = datetime.utcnow()
    
    await alert.save()
    
    return AlertResponse(
        id=str(alert.id),
        establishment_id=str(alert.establishment_id),
        risk_id=str(alert.risk_id),
        title=alert.title,
        description=alert.description,
        status=alert.status,
        priority=alert.priority,
        is_read=alert.is_read,
        created_at=alert.created_at,
        due_date=alert.due_date,
        completed_at=alert.completed_at,
        notes=alert.notes,
        comments=[CommentSchema(
            user_id=str(c.user_id),
            text=c.text,
            created_at=c.created_at
        ) for c in alert.comments]
    )


@router.put("/{alert_id}/read", response_model=AlertResponse)
async def mark_alert_as_read(
    alert_id: str,
    read_update: AlertReadUpdate,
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
            detail="Not authorized to update this alert"
        )
    
    alert.is_read = read_update.is_read
    await alert.save()
    
    return AlertResponse(
        id=str(alert.id),
        establishment_id=str(alert.establishment_id),
        risk_id=str(alert.risk_id),
        title=alert.title,
        description=alert.description,
        status=alert.status,
        priority=alert.priority,
        is_read=alert.is_read,
        created_at=alert.created_at,
        due_date=alert.due_date,
        completed_at=alert.completed_at,
        notes=alert.notes,
        comments=[CommentSchema(
            user_id=str(c.user_id),
            text=c.text,
            created_at=c.created_at
        ) for c in alert.comments]
    )


@router.post("/{alert_id}/comments", response_model=AlertResponse)
async def add_comment_to_alert(
    alert_id: str,
    comment_data: CommentCreate,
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
            detail="Not authorized to comment on this alert"
        )
    
    comment = Comment(
        user_id=current_user.id,
        text=comment_data.text,
        created_at=datetime.utcnow()
    )
    
    alert.comments.append(comment)
    await alert.save()
    
    return AlertResponse(
        id=str(alert.id),
        establishment_id=str(alert.establishment_id),
        risk_id=str(alert.risk_id),
        title=alert.title,
        description=alert.description,
        status=alert.status,
        priority=alert.priority,
        is_read=alert.is_read,
        created_at=alert.created_at,
        due_date=alert.due_date,
        completed_at=alert.completed_at,
        notes=alert.notes,
        comments=[CommentSchema(
            user_id=str(c.user_id),
            text=c.text,
            created_at=c.created_at
        ) for c in alert.comments]
    )


@router.get("/{alert_id}/comments", response_model=list[CommentSchema])
async def get_alert_comments(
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
            detail="Not authorized to access these comments"
        )
    
    return [
        CommentSchema(
            user_id=str(c.user_id),
            text=c.text,
            created_at=c.created_at
        )
        for c in alert.comments
    ]
