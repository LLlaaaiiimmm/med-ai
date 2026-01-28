from enum import Enum
from datetime import datetime
from beanie import Document, Link
from pydantic import Field
from app.models.user import User

class SubscriptionStatus(str, Enum):
    ACTIVE = "active"
    CANCELED = "canceled"
    EXPIRED = "expired"
    PENDING = "pending"

class Subscription(Document):
    user: Link[User]
    plan_name: str
    status: SubscriptionStatus = SubscriptionStatus.PENDING
    start_date: datetime = Field(default_factory=datetime.utcnow)
    end_date: datetime
    stripe_subscription_id: Optional[str] = None

    class Settings:
        name = "subscriptions"
