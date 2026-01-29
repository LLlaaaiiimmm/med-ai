from enum import Enum


class UserRole(str, Enum):
    OWNER = "owner"
    ADMIN = "admin"
    SUPPORT = "support"


class UserStatus(str, Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    BANNED = "banned"


class EstablishmentType(str, Enum):
    LOUNGE_BAR = "lounge_bar"
    HOOKAH_LOUNGE = "hookah_lounge"


class EstablishmentStatus(str, Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    CLOSED = "closed"


class LicenseStatus(str, Enum):
    VALID = "valid"
    EXPIRED = "expired"
    PENDING = "pending"


class RiskCategory(str, Enum):
    REGULATORY = "regulatory"
    FINANCIAL = "financial"
    SUPPLY = "supply"
    REPUTATION = "reputation"
    LICENSE = "license"


class Severity(str, Enum):
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class AlertStatus(str, Enum):
    ACTIVE = "active"
    COMPLETED = "completed"
    CLOSED = "closed"


class Priority(str, Enum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class ActionStatus(str, Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"


class SubscriptionPlan(str, Enum):
    MONTHLY = "monthly"
    YEARLY = "yearly"


class SubscriptionStatus(str, Enum):
    ACTIVE = "active"
    EXPIRED = "expired"
    CANCELLED = "cancelled"


class Currency(str, Enum):
    RUB = "RUB"
    USD = "USD"


class PaymentStatus(str, Enum):
    PENDING = "pending"
    COMPLETED = "completed"
    FAILED = "failed"
    REFUNDED = "refunded"


class PaymentProvider(str, Enum):
    STRIPE = "stripe"
    YANDEX_KASSA = "yandex_kassa"


class PaymentMethod(str, Enum):
    CARD = "card"
    APPLE_PAY = "apple_pay"
    GOOGLE_PAY = "google_pay"


class Language(str, Enum):
    RU = "ru"
    EN = "en"


class Theme(str, Enum):
    LIGHT = "light"
    DARK = "dark"
    SYSTEM = "system"


# Subscription prices
SUBSCRIPTION_PRICES = {
    SubscriptionPlan.MONTHLY: {
        Currency.RUB: 990.0,
        Currency.USD: 9.99
    },
    SubscriptionPlan.YEARLY: {
        Currency.RUB: 9990.0,
        Currency.USD: 99.99
    }
}

# Risk colors
RISK_COLORS = {
    Severity.CRITICAL: "#DC2626",
    Severity.HIGH: "#F59E0B",
    Severity.MEDIUM: "#10B981",
    Severity.LOW: "#6B7280"
}

# Alert colors
ALERT_COLORS = {
    AlertStatus.ACTIVE: "#2563EB",
    AlertStatus.COMPLETED: "#10B981",
    AlertStatus.CLOSED: "#6B7280"
}
