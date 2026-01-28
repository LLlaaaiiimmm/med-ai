from fastapi import APIRouter
from app.api.v1.endpoints import auth, users, establishments, risks, alerts, actions, subscriptions, dashboard

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(establishments.router, prefix="/establishments", tags=["establishments"])
api_router.include_router(risks.router, prefix="/risks", tags=["risks"])
api_router.include_router(alerts.router, prefix="/alerts", tags=["alerts"])
api_router.include_router(actions.router, prefix="/actions", tags=["actions"])
api_router.include_router(subscriptions.router, prefix="/subscriptions", tags=["subscriptions"])
api_router.include_router(dashboard.router, prefix="/dashboard", tags=["dashboard"])
