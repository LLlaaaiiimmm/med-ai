from fastapi import APIRouter, HTTPException, status, Depends, Request
from app.schemas.payment import (
    PaymentResponse,
    StripeCheckoutRequest,
    StripeCheckoutResponse
)
from app.middleware.auth import get_current_active_user
from app.models.user import User
from app.models.payment import Payment
from app.models.subscription import Subscription
from app.services.payment_service import PaymentService
from bson import ObjectId

router = APIRouter(prefix="/payments", tags=["Payments"])


@router.post("/stripe/checkout", response_model=StripeCheckoutResponse)
async def create_stripe_checkout(
    checkout_request: StripeCheckoutRequest,
    current_user: User = Depends(get_current_active_user)
):
    subscription = await Subscription.get(ObjectId(checkout_request.subscription_id))
    
    if not subscription:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Subscription not found"
        )
    
    if subscription.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to create payment for this subscription"
        )
    
    result = await PaymentService.create_stripe_checkout_session(
        subscription=subscription,
        success_url=checkout_request.success_url,
        cancel_url=checkout_request.cancel_url
    )
    
    if not result:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create checkout session"
        )
    
    return StripeCheckoutResponse(
        checkout_url=result['checkout_url'],
        session_id=result['session_id']
    )


@router.get("/{payment_id}", response_model=PaymentResponse)
async def get_payment(
    payment_id: str,
    current_user: User = Depends(get_current_active_user)
):
    payment = await Payment.get(ObjectId(payment_id))
    
    if not payment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Payment not found"
        )
    
    if payment.user_id != current_user.id and current_user.role not in ["admin", "support"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this payment"
        )
    
    return PaymentResponse(
        id=str(payment.id),
        subscription_id=str(payment.subscription_id),
        user_id=str(payment.user_id),
        amount=payment.amount,
        currency=payment.currency,
        status=payment.status,
        payment_provider=payment.payment_provider,
        provider_transaction_id=payment.provider_transaction_id,
        created_at=payment.created_at,
        updated_at=payment.updated_at,
        receipt_url=payment.receipt_url
    )


@router.post("/webhook/stripe", status_code=status.HTTP_200_OK)
async def stripe_webhook(request: Request):
    payload = await request.body()
    signature = request.headers.get('stripe-signature')
    
    if not signature:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Missing stripe signature"
        )
    
    success = await PaymentService.process_stripe_webhook(payload, signature)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Webhook processing failed"
        )
    
    return {"status": "success"}
