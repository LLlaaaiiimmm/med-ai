from beanie import Document
from pydantic import Field
from datetime import datetime
from typing import Optional
from bson import ObjectId
from app.utils.constants import SubscriptionPlan, SubscriptionStatus, Currency, PaymentMethod


class Subscription(Document):
    user_id: ObjectId = Field(..., index=True, unique=True)
    plan: SubscriptionPlan
    status: SubscriptionStatus = SubscriptionStatus.ACTIVE
    price: float
    currency: Currency = Currency.USD
    started_at: datetime = Field(default_factory=datetime.utcnow)
    expires_at: datetime
    auto_renew: bool = True
    payment_method: Optional[PaymentMethod] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    class Settings:
        name = "subscriptions"
        indexes = [
            "user_id",
            "status",
            ("user_id", "status"),
        ]
    
    class Config:
        json_schema_extra = {
            "example": {
                "plan": "monthly",
                "status": "active",
                "price": 9.99,
                "currency": "USD",
                "expires_at": "2024-03-01T00:00:00Z",
                "auto_renew": True,
                "payment_method": "card"
            }
        }
