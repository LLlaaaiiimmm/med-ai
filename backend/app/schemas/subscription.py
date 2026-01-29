from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List
from app.utils.constants import SubscriptionPlan, SubscriptionStatus, Currency, PaymentMethod


class SubscriptionCreate(BaseModel):
    plan: SubscriptionPlan
    currency: Currency = Currency.USD
    payment_method: Optional[PaymentMethod] = None


class SubscriptionUpdate(BaseModel):
    plan: Optional[SubscriptionPlan] = None
    auto_renew: Optional[bool] = None
    payment_method: Optional[PaymentMethod] = None


class SubscriptionResponse(BaseModel):
    id: str
    user_id: str
    plan: SubscriptionPlan
    status: SubscriptionStatus
    price: float
    currency: Currency
    started_at: datetime
    expires_at: datetime
    auto_renew: bool
    payment_method: Optional[PaymentMethod] = None
    created_at: datetime
    
    class Config:
        from_attributes = True


class SubscriptionRenewRequest(BaseModel):
    payment_method: Optional[PaymentMethod] = None
