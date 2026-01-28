from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
from app.core.database import get_db
from models.alert import Alert

router = APIRouter(prefix="/alerts", tags=["alerts"])

@router.get("/{establishment_id}")
async def get_alerts_for_establishment(
    establishment_id: str,
    status: Optional[str] = None,
    type: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Alert).filter(Alert.establishment_id == establishment_id)
    
    if status:
        query = query.filter(Alert.status == status)
    if type:
        query = query.filter(Alert.type == type)
    
    alerts = query.all()
    return alerts

@router.get("/details/{alert_id}")
async def get_alert_details(alert_id: str, db: Session = Depends(get_db)):
    alert = db.query(Alert).filter(Alert.id == alert_id).first()
    if not alert:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Alert not found"
        )
    return alert

@router.post("/{alert_id}/comments")
async def add_comment_to_alert(
    alert_id: str,
    content: str,
    db: Session = Depends(get_db)
):
    alert = db.query(Alert).filter(Alert.id == alert_id).first()
    if not alert:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Alert not found"
        )
    
    return {
        "id": "comment_id",
        "alert_id": alert_id,
        "user_id": "user_id",
        "user_name": "John Doe",
        "content": content,
        "created_at": datetime.utcnow().isoformat()
    }

@router.put("/{alert_id}/read")
async def mark_alert_as_read(alert_id: str, db: Session = Depends(get_db)):
    alert = db.query(Alert).filter(Alert.id == alert_id).first()
    if not alert:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Alert not found"
        )
    
    alert.is_read = True
    alert.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(alert)
    return alert

@router.put("/{alert_id}/status")
async def update_alert_status(alert_id: str, status: str, db: Session = Depends(get_db)):
    alert = db.query(Alert).filter(Alert.id == alert_id).first()
    if not alert:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Alert not found"
        )
    
    alert.status = status
    alert.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(alert)
    return alert

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_alert(
    establishment_id: str,
    type: str,
    title: str,
    description: str,
    priority: str = "medium",
    due_date: Optional[datetime] = None,
    db: Session = Depends(get_db)
):
    new_alert = Alert(
        establishment_id=establishment_id,
        type=type,
        title=title,
        description=description,
        priority=priority,
        due_date=due_date
    )
    
    db.add(new_alert)
    db.commit()
    db.refresh(new_alert)
    return new_alert