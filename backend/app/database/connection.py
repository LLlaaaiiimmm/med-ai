from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from app.config import settings
from typing import Optional


class Database:
    client: Optional[AsyncIOMotorClient] = None


db = Database()


async def connect_to_mongo():
    db.client = AsyncIOMotorClient(
        settings.MONGODB_URL,
        minPoolSize=settings.MONGODB_MIN_POOL_SIZE,
        maxPoolSize=settings.MONGODB_MAX_POOL_SIZE
    )
    
    from app.models.user import User
    from app.models.establishment import Establishment
    from app.models.risk import Risk
    from app.models.alert import Alert
    from app.models.action import Action
    from app.models.subscription import Subscription
    from app.models.payment import Payment
    
    await init_beanie(
        database=db.client[settings.MONGODB_DB_NAME],
        document_models=[
            User,
            Establishment,
            Risk,
            Alert,
            Action,
            Subscription,
            Payment
        ]
    )
    print(f"Connected to MongoDB: {settings.MONGODB_DB_NAME}")


async def close_mongo_connection():
    if db.client:
        db.client.close()
        print("Closed MongoDB connection")


def get_database():
    return db.client[settings.MONGODB_DB_NAME]
