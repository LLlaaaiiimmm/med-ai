# Lounge Risk Management Backend

This is a production-ready backend for a risk management application designed for lounge bars and hookah lounges.

## Stack
- **Python 3.10+**
- **FastAPI**: High-performance web framework.
- **MongoDB**: NoSQL database for flexible data modeling.
- **Beanie**: ODM for MongoDB (based on Motor and Pydantic).
- **Redis**: Caching layer.
- **JWT**: Secure authentication.

## Project Structure
```
app/
├── api/             # API routes and dependencies
├── core/            # Configuration, database, and security
├── models/          # MongoDB models (Beanie)
├── schemas/         # Pydantic schemas (Request/Response)
├── services/        # Business logic (if needed)
├── utils/           # Utilities (Redis, logging)
└── main.py          # Entry point
```

## Setup & Running

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure environment**:
   Create a `.env` file based on the provided template:
   ```env
   PROJECT_NAME="Lounge Risk Management"
   MONGODB_URL="mongodb://localhost:27017"
   DATABASE_NAME="lounge_risk_db"
   REDIS_URL="redis://localhost:6379/0"
   SECRET_KEY="your-super-secret-key"
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```

3. **Run the application**:
   ```bash
   uvicorn app.main:app --reload
   ```

4. **API Documentation**:
   Once running, visit:
   - Swagger UI: `http://localhost:8000/docs`
   - ReDoc: `http://localhost:8000/redoc`

## Features
- **Authentication**: JWT-based auth with access and refresh tokens.
- **Roles**: Owner, Admin, Support.
- **Establishment Management**: CRUD for lounge bars.
- **Risk Catalog**: Pre-defined risks (Regulatory, Finance, etc.).
- **Alerts & Actions**: Real-time risk tracking and mitigation steps.
- **Subscriptions**: Preparation for Stripe integration.
- **Dashboard**: Aggregated risk summary for owners.
- **Caching**: Redis integration for frequently accessed data.
- **Logging**: Structured logging for audit and debugging.

## Integration Prep
- **Payments**: The `Subscription` model and endpoints are designed to integrate with Stripe webhooks.
- **Push Notifications**: Can be easily added to the `Alert` creation service.
