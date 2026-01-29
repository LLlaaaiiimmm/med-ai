import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from datetime import datetime, timedelta
from app.models import User, Establishment, Risk, Alert, Action, Subscription, Payment
from app.utils.security import get_password_hash
from app.utils.constants import (
    RiskCategory, Severity, EstablishmentType,
    AlertStatus, Priority, ActionStatus,
    SubscriptionPlan, Currency, RISK_COLORS
)
from app.config import settings


async def seed_database():
    client = AsyncIOMotorClient(settings.MONGODB_URL)
    db = client[settings.MONGODB_DB_NAME]
    
    await init_beanie(
        database=db,
        document_models=[User, Establishment, Risk, Alert, Action, Subscription, Payment]
    )
    
    print("🌱 Seeding database...")
    
    await User.delete_all()
    await Establishment.delete_all()
    await Risk.delete_all()
    await Alert.delete_all()
    await Action.delete_all()
    await Subscription.delete_all()
    await Payment.delete_all()
    
    demo_user = User(
        email="demo@riskmonitor.com",
        password_hash=get_password_hash("demo123456"),
        name="Demo User",
        phone="+79001234567",
        company_name="Demo Lounge Group"
    )
    await demo_user.insert()
    print(f"✅ Created demo user: {demo_user.email}")
    
    risks_data = [
        {
            "category": RiskCategory.REGULATORY,
            "name": "Smoking Ban Violation",
            "description": "Risk of violating smoking regulations in public spaces",
            "severity": Severity.CRITICAL,
            "icon": "smoking_ban",
            "color": RISK_COLORS[Severity.CRITICAL],
            "mitigation_steps": "Ensure proper ventilation and designated smoking areas"
        },
        {
            "category": RiskCategory.LICENSE,
            "name": "License Expiration",
            "description": "Operating license or alcohol license expiring soon",
            "severity": Severity.CRITICAL,
            "icon": "license",
            "color": RISK_COLORS[Severity.CRITICAL],
            "mitigation_steps": "Renew licenses 30 days before expiration"
        },
        {
            "category": RiskCategory.FINANCIAL,
            "name": "Revenue Decline",
            "description": "Monthly revenue showing declining trend",
            "severity": Severity.HIGH,
            "icon": "trending_down",
            "color": RISK_COLORS[Severity.HIGH],
            "mitigation_steps": "Review pricing, marketing, and customer service"
        },
        {
            "category": RiskCategory.SUPPLY,
            "name": "Supplier Reliability Issues",
            "description": "Problems with product quality or delivery delays",
            "severity": Severity.MEDIUM,
            "icon": "local_shipping",
            "color": RISK_COLORS[Severity.MEDIUM],
            "mitigation_steps": "Diversify suppliers and maintain backup vendors"
        },
        {
            "category": RiskCategory.REPUTATION,
            "name": "Negative Online Reviews",
            "description": "Increasing negative feedback on social media and review sites",
            "severity": Severity.MEDIUM,
            "icon": "star_border",
            "color": RISK_COLORS[Severity.MEDIUM],
            "mitigation_steps": "Respond promptly and improve customer experience"
        }
    ]
    
    created_risks = []
    for risk_data in risks_data:
        risk = Risk(**risk_data)
        await risk.insert()
        created_risks.append(risk)
    print(f"✅ Created {len(created_risks)} risks")
    
    establishment = Establishment(
        owner_id=demo_user.id,
        name="Golden Hookah Lounge",
        type=EstablishmentType.HOOKAH_LOUNGE,
        address="123 Main Street, Building 5",
        city="Moscow",
        region="Moscow Region",
        phone="+74951234567",
        email="info@goldenhookah.com",
        employee_count=15
    )
    await establishment.insert()
    print(f"✅ Created establishment: {establishment.name}")
    
    alerts_data = [
        {
            "risk": created_risks[1],
            "title": "Alcohol License Expiring in 30 Days",
            "description": "Your alcohol service license will expire on " + 
                         (datetime.utcnow() + timedelta(days=30)).strftime("%Y-%m-%d"),
            "priority": Priority.HIGH,
            "due_date": datetime.utcnow() + timedelta(days=25)
        },
        {
            "risk": created_risks[2],
            "title": "Monthly Revenue Down 15%",
            "description": "Revenue for this month is 15% lower compared to last month",
            "priority": Priority.MEDIUM,
            "due_date": datetime.utcnow() + timedelta(days=7)
        },
        {
            "risk": created_risks[4],
            "title": "New Negative Review on Google",
            "description": "A customer left a 2-star review complaining about service quality",
            "priority": Priority.LOW,
            "due_date": datetime.utcnow() + timedelta(days=3)
        }
    ]
    
    created_alerts = []
    for alert_data in alerts_data:
        risk = alert_data.pop("risk")
        alert = Alert(
            establishment_id=establishment.id,
            risk_id=risk.id,
            **alert_data
        )
        await alert.insert()
        created_alerts.append(alert)
    print(f"✅ Created {len(created_alerts)} alerts")
    
    action = Action(
        alert_id=created_alerts[0].id,
        title="Submit License Renewal Application",
        description="Prepare and submit all required documents for alcohol license renewal",
        priority=Priority.HIGH,
        deadline=datetime.utcnow() + timedelta(days=20),
        assigned_to="Demo User"
    )
    await action.insert()
    print(f"✅ Created action for license renewal")
    
    subscription = Subscription(
        user_id=demo_user.id,
        plan=SubscriptionPlan.MONTHLY,
        price=9.99,
        currency=Currency.USD,
        expires_at=datetime.utcnow() + timedelta(days=30)
    )
    await subscription.insert()
    print(f"✅ Created subscription for demo user")
    
    print("\n🎉 Database seeding completed!")
    print(f"\n📧 Demo Login:")
    print(f"   Email: demo@riskmonitor.com")
    print(f"   Password: demo123456")
    
    client.close()


if __name__ == "__main__":
    asyncio.run(seed_database())
