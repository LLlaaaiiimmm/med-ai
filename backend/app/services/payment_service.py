import stripe
from datetime import datetime, timedelta
from typing import Optional, Dict
from app.config import settings
from app.models.payment import Payment
from app.models.subscription import Subscription
from app.utils.constants import PaymentStatus, PaymentProvider
from bson import ObjectId
import logging

logger = logging.getLogger(__name__)

if settings.STRIPE_SECRET_KEY:
    stripe.api_key = settings.STRIPE_SECRET_KEY


class PaymentService:
    @staticmethod
    async def create_stripe_checkout_session(
        subscription: Subscription,
        success_url: str,
        cancel_url: str
    ) -> Optional[Dict[str, str]]:
        try:
            session = stripe.checkout.Session.create(
                payment_method_types=['card'],
                line_items=[{
                    'price_data': {
                        'currency': subscription.currency.lower(),
                        'unit_amount': int(subscription.price * 100),
                        'product_data': {
                            'name': f'Risk Monitor {subscription.plan.value.title()} Subscription',
                        },
                    },
                    'quantity': 1,
                }],
                mode='payment',
                success_url=success_url,
                cancel_url=cancel_url,
                metadata={
                    'subscription_id': str(subscription.id)
                }
            )
            
            return {
                'checkout_url': session.url,
                'session_id': session.id
            }
        
        except Exception as e:
            logger.error(f"Stripe checkout session creation failed: {str(e)}")
            return None
    
    @staticmethod
    async def process_stripe_webhook(payload: dict, signature: str) -> bool:
        try:
            event = stripe.Webhook.construct_event(
                payload,
                signature,
                settings.STRIPE_WEBHOOK_SECRET
            )
            
            if event['type'] == 'checkout.session.completed':
                session = event['data']['object']
                subscription_id = session['metadata']['subscription_id']
                
                payment = Payment(
                    subscription_id=ObjectId(subscription_id),
                    user_id=ObjectId(),
                    amount=session['amount_total'] / 100,
                    currency=session['currency'].upper(),
                    status=PaymentStatus.COMPLETED,
                    payment_provider=PaymentProvider.STRIPE,
                    provider_transaction_id=session['payment_intent']
                )
                await payment.insert()
                
                subscription = await Subscription.get(ObjectId(subscription_id))
                if subscription:
                    subscription.status = "active"
                    await subscription.save()
                
                return True
            
            return False
        
        except Exception as e:
            logger.error(f"Stripe webhook processing failed: {str(e)}")
            return False
    
    @staticmethod
    async def create_payment_record(
        subscription_id: str,
        user_id: str,
        amount: float,
        currency: str,
        provider: PaymentProvider,
        transaction_id: Optional[str] = None
    ) -> Payment:
        payment = Payment(
            subscription_id=ObjectId(subscription_id),
            user_id=ObjectId(user_id),
            amount=amount,
            currency=currency,
            status=PaymentStatus.PENDING,
            payment_provider=provider,
            provider_transaction_id=transaction_id
        )
        await payment.insert()
        return payment
    
    @staticmethod
    async def update_payment_status(
        payment_id: str,
        status: PaymentStatus,
        transaction_id: Optional[str] = None
    ) -> bool:
        payment = await Payment.get(ObjectId(payment_id))
        if not payment:
            return False
        
        payment.status = status
        if transaction_id:
            payment.provider_transaction_id = transaction_id
        payment.updated_at = datetime.utcnow()
        await payment.save()
        
        return True
