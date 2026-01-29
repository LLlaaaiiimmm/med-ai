from fastapi import APIRouter, HTTPException, status, Depends, Query
from datetime import datetime, timedelta
from app.schemas.subscription import (
    SubscriptionCreate,
    SubscriptionUpdate,
    SubscriptionResponse,
    SubscriptionRenewRequest
)
from app.schemas.payment import PaymentResponse, PaymentListResponse
from app.middleware.auth import get_current_active_user
from app.models.user import User
from app.models.subscription import Subscription
from app.models.payment import Payment
from app.utils.constants import SUBSCRIPTION_PRICES, SubscriptionStatus
from bson import ObjectId
import math

router = APIRouter(prefix="/subscriptions", tags=["Subscriptions"])


@router.get("/user/{user_id}", response_model=SubscriptionResponse)
async def get_user_subscription(
    user_id: str,
    current_user: User = Depends(get_current_active_user)
):
    if str(current_user.id) != user_id and current_user.role not in ["admin", "support"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this subscription"
        )
    
    subscription = await Subscription.find_one(Subscription.user_id == ObjectId(user_id))
    
    if not subscription:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Subscription not found"
        )
    
    return SubscriptionResponse(
        id=str(subscription.id),
        user_id=str(subscription.user_id),
        plan=subscription.plan,
        status=subscription.status,
        price=subscription.price,
        currency=subscription.currency,
        started_at=subscription.started_at,
        expires_at=subscription.expires_at,
        auto_renew=subscription.auto_renew,
        payment_method=subscription.payment_method,
        created_at=subscription.created_at
    )


@router.get("/me", response_model=SubscriptionResponse)
async def get_current_user_subscription(
    current_user: User = Depends(get_current_active_user)
):
    subscription = await Subscription.find_one(Subscription.user_id == current_user.id)
    
    if not subscription:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No active subscription found"
        )
    
    return SubscriptionResponse(
        id=str(subscription.id),
        user_id=str(subscription.user_id),
        plan=subscription.plan,
        status=subscription.status,
        price=subscription.price,
        currency=subscription.currency,
        started_at=subscription.started_at,
        expires_at=subscription.expires_at,
        auto_renew=subscription.auto_renew,
        payment_method=subscription.payment_method,
        created_at=subscription.created_at
    )


@router.post("/", response_model=SubscriptionResponse, status_code=status.HTTP_201_CREATED)
async def create_subscription(
    subscription_data: SubscriptionCreate,
    current_user: User = Depends(get_current_active_user)
):
    existing_subscription = await Subscription.find_one(
        Subscription.user_id == current_user.id
    )
    
    if existing_subscription and existing_subscription.status == SubscriptionStatus.ACTIVE:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User already has an active subscription"
        )
    
    price = SUBSCRIPTION_PRICES[subscription_data.plan][subscription_data.currency]
    
    if subscription_data.plan == "monthly":
        expires_at = datetime.utcnow() + timedelta(days=30)
    else:
        expires_at = datetime.utcnow() + timedelta(days=365)
    
    subscription = Subscription(
        user_id=current_user.id,
        plan=subscription_data.plan,
        price=price,
        currency=subscription_data.currency,
        expires_at=expires_at,
        payment_method=subscription_data.payment_method
    )
    
    await subscription.insert()
    
    return SubscriptionResponse(
        id=str(subscription.id),
        user_id=str(subscription.user_id),
        plan=subscription.plan,
        status=subscription.status,
        price=subscription.price,
        currency=subscription.currency,
        started_at=subscription.started_at,
        expires_at=subscription.expires_at,
        auto_renew=subscription.auto_renew,
        payment_method=subscription.payment_method,
        created_at=subscription.created_at
    )


@router.put("/{subscription_id}", response_model=SubscriptionResponse)
async def update_subscription(
    subscription_id: str,
    subscription_update: SubscriptionUpdate,
    current_user: User = Depends(get_current_active_user)
):
    subscription = await Subscription.get(ObjectId(subscription_id))
    
    if not subscription:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Subscription not found"
        )
    
    if subscription.user_id != current_user.id and current_user.role not in ["admin", "support"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this subscription"
        )
    
    if subscription_update.plan is not None:
        subscription.plan = subscription_update.plan
        subscription.price = SUBSCRIPTION_PRICES[subscription_update.plan][subscription.currency]
    
    if subscription_update.auto_renew is not None:
        subscription.auto_renew = subscription_update.auto_renew
    
    if subscription_update.payment_method is not None:
        subscription.payment_method = subscription_update.payment_method
    
    await subscription.save()
    
    return SubscriptionResponse(
        id=str(subscription.id),
        user_id=str(subscription.user_id),
        plan=subscription.plan,
        status=subscription.status,
        price=subscription.price,
        currency=subscription.currency,
        started_at=subscription.started_at,
        expires_at=subscription.expires_at,
        auto_renew=subscription.auto_renew,
        payment_method=subscription.payment_method,
        created_at=subscription.created_at
    )


@router.post("/{subscription_id}/renew", response_model=SubscriptionResponse)
async def renew_subscription(
    subscription_id: str,
    renew_request: SubscriptionRenewRequest,
    current_user: User = Depends(get_current_active_user)
):
    subscription = await Subscription.get(ObjectId(subscription_id))
    
    if not subscription:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Subscription not found"
        )
    
    if subscription.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to renew this subscription"
        )
    
    if subscription.plan == "monthly":
        subscription.expires_at += timedelta(days=30)
    else:
        subscription.expires_at += timedelta(days=365)
    
    subscription.status = SubscriptionStatus.ACTIVE
    
    if renew_request.payment_method:
        subscription.payment_method = renew_request.payment_method
    
    await subscription.save()
    
    return SubscriptionResponse(
        id=str(subscription.id),
        user_id=str(subscription.user_id),
        plan=subscription.plan,
        status=subscription.status,
        price=subscription.price,
        currency=subscription.currency,
        started_at=subscription.started_at,
        expires_at=subscription.expires_at,
        auto_renew=subscription.auto_renew,
        payment_method=subscription.payment_method,
        created_at=subscription.created_at
    )


@router.get("/{user_id}/payments", response_model=PaymentListResponse)
async def get_user_payments(
    user_id: str,
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    current_user: User = Depends(get_current_active_user)
):
    if str(current_user.id) != user_id and current_user.role not in ["admin", "support"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access these payments"
        )
    
    skip = (page - 1) * page_size
    
    payments = await Payment.find(
        Payment.user_id == ObjectId(user_id)
    ).skip(skip).limit(page_size).sort("-created_at").to_list()
    
    total = await Payment.find(Payment.user_id == ObjectId(user_id)).count()
    total_pages = math.ceil(total / page_size)
    
    items = [
        PaymentResponse(
            id=str(p.id),
            subscription_id=str(p.subscription_id),
            user_id=str(p.user_id),
            amount=p.amount,
            currency=p.currency,
            status=p.status,
            payment_provider=p.payment_provider,
            provider_transaction_id=p.provider_transaction_id,
            created_at=p.created_at,
            updated_at=p.updated_at,
            receipt_url=p.receipt_url
        )
        for p in payments
    ]
    
    return PaymentListResponse(
        items=items,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages
    )


@router.delete("/{subscription_id}", status_code=status.HTTP_200_OK)
async def cancel_subscription(
    subscription_id: str,
    current_user: User = Depends(get_current_active_user)
):
    subscription = await Subscription.get(ObjectId(subscription_id))
    
    if not subscription:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Subscription not found"
        )
    
    if subscription.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to cancel this subscription"
        )
    
    subscription.status = SubscriptionStatus.CANCELLED
    subscription.auto_renew = False
    await subscription.save()
    
    return {"message": "Subscription cancelled successfully"}
