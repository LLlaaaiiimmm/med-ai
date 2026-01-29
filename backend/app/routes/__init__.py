from .auth import router as auth_router
from .users import router as users_router
from .establishments import router as establishments_router
from .risks import router as risks_router
from .alerts import router as alerts_router
from .actions import router as actions_router
from .subscriptions import router as subscriptions_router
from .payments import router as payments_router
from .dashboard import router as dashboard_router

__all__ = [
    "auth_router",
    "users_router",
    "establishments_router",
    "risks_router",
    "alerts_router",
    "actions_router",
    "subscriptions_router",
    "payments_router",
    "dashboard_router"
]
