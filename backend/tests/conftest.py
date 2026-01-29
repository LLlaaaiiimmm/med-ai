import pytest
import asyncio
from httpx import AsyncClient
from beanie import init_beanie
from motor.motor_asyncio import AsyncIOMotorClient
from app.main import app
from app.models import User, Establishment, Risk, Alert, Action, Subscription, Payment


@pytest.fixture(scope="session")
def event_loop():
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture(scope="session")
async def mongodb_client():
    client = AsyncIOMotorClient("mongodb://localhost:27017")
    yield client
    client.close()


@pytest.fixture(scope="function")
async def database(mongodb_client):
    db = mongodb_client["test_risk_monitor"]
    
    await init_beanie(
        database=db,
        document_models=[User, Establishment, Risk, Alert, Action, Subscription, Payment]
    )
    
    yield db
    
    await db.client.drop_database("test_risk_monitor")


@pytest.fixture
async def client(database):
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac


@pytest.fixture
async def test_user(database):
    from app.utils.security import get_password_hash
    
    user = User(
        email="test@example.com",
        password_hash=get_password_hash("testpassword123"),
        name="Test User",
        phone="+79001234567",
        company_name="Test Company"
    )
    await user.insert()
    return user


@pytest.fixture
async def auth_headers(test_user):
    from app.utils.security import create_access_token
    
    access_token = create_access_token({"sub": str(test_user.id)})
    return {"Authorization": f"Bearer {access_token}"}
