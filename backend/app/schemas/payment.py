from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List
from app.utils.constants import Currency, PaymentStatus, PaymentProvider


class PaymentCreate(BaseModel):
    subscription_id: str
    amount: float
    currency: Currency = Currency.USD
    payment_provider: PaymentProvider


class PaymentResponse(BaseModel):
    id: str
    subscription_id: str
    user_id: str
    amount: float
    currency: Currency
    status: PaymentStatus
    payment_provider: PaymentProvider
    provider_transaction_id: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    receipt_url: Optional[str] = None
    
    class Config:
        from_attributes = True


class PaymentListResponse(BaseModel):
    items: List[PaymentResponse]
    total: int
    page: int
    page_size: int
    total_pages: int


class StripeCheckoutRequest(BaseModel):
    subscription_id: str
    success_url: str
    cancel_url: str


class StripeCheckoutResponse(BaseModel):
    checkout_url: str
    session_id: str
