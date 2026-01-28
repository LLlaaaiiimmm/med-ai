from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from app.api import deps
from app.models.user import User
from app.models.subscription import Subscription, SubscriptionStatus
from pydantic import BaseModel
from beanie import PydanticObjectId
from datetime import datetime, timedelta

router = APIRouter()

class SubscriptionOut(BaseModel):
    id: str
    user_id: str
    plan_name: str
    status: str
    start_date: datetime
    end_date: datetime

class SubscriptionCreate(BaseModel):
    plan_name: str

@router.post("/", response_model=SubscriptionOut)
async def create_subscription(
    sub_in: SubscriptionCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    # Simulating subscription creation (e.g. after successful payment)
    subscription = Subscription(
        user=current_user,
        plan_name=sub_in.plan_name,
        status=SubscriptionStatus.ACTIVE,
        start_date=datetime.utcnow(),
        end_date=datetime.utcnow() + timedelta(days=30)
    )
    await subscription.insert()
    
    return SubscriptionOut(
        id=str(subscription.id),
        user_id=str(current_user.id),
        plan_name=subscription.plan_name,
        status=subscription.status,
        start_date=subscription.start_date,
        end_date=subscription.end_date
    )

@router.get("/{user_id}", response_model=List[SubscriptionOut])
async def read_user_subscriptions(
    user_id: str,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    if str(current_user.id) != user_id and current_user.role != "support":
        raise HTTPException(status_code=403, detail="Not enough permissions")
        
    subscriptions = await Subscription.find(Subscription.user.id == PydanticObjectId(user_id)).to_list()
    return [
        SubscriptionOut(
            id=str(s.id),
            user_id=str(s.user.to_ref().id),
            plan_name=s.plan_name,
            status=s.status,
            start_date=s.start_date,
            end_date=s.end_date
        ) for s in subscriptions
    ]
