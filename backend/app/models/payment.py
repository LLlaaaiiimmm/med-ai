from beanie import Document
from pydantic import Field
from datetime import datetime
from typing import Optional
from bson import ObjectId
from app.utils.constants import Currency, PaymentStatus, PaymentProvider


class Payment(Document):
    subscription_id: ObjectId = Field(..., index=True)
    user_id: ObjectId = Field(..., index=True)
    amount: float
    currency: Currency = Currency.USD
    status: PaymentStatus = PaymentStatus.PENDING
    payment_provider: PaymentProvider
    provider_transaction_id: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    receipt_url: Optional[str] = None
    
    class Settings:
        name = "payments"
        indexes = [
            "subscription_id",
            "user_id",
            "status",
            "provider_transaction_id",
        ]
    
    class Config:
        json_schema_extra = {
            "example": {
                "amount": 9.99,
                "currency": "USD",
                "status": "completed",
                "payment_provider": "stripe",
                "provider_transaction_id": "ch_1234567890"
            }
        }
