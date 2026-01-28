from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from app.core.config import settings
from app.models.user import User
from app.models.establishment import Establishment
from app.models.risk import Risk
from app.models.alert import Alert
from app.models.action import Action
from app.models.subscription import Subscription
from app.models.audit_log import AuditLog

async def init_db():
    client = AsyncIOMotorClient(settings.MONGODB_URL)
    await init_beanie(
        database=client[settings.DATABASE_NAME],
        document_models=[
            User,
            Establishment,
            Risk,
            Alert,
            Action,
            Subscription,
            AuditLog
        ]
    )
