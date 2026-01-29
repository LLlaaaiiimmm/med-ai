# Risk Monitor API

Full-featured FastAPI backend for Risk Monitor mobile application - risk management system for lounge bars and hookah lounges.

## 🛠️ Tech Stack

- **Framework**: FastAPI
- **Database**: MongoDB
- **ORM**: Motor + Beanie (async)
- **Authentication**: JWT (PyJWT)
- **Validation**: Pydantic
- **Email**: SMTP (aiosmtplib)
- **Payment**: Stripe
- **Push Notifications**: Firebase Admin SDK
- **Task Queue**: Celery + Redis

## 📋 Features

- ✅ User authentication (register, login, refresh token, password reset)
- ✅ User profile management
- ✅ Establishment management
- ✅ Risk catalog
- ✅ Alert management with comments
- ✅ Action tracking
- ✅ Subscription management
- ✅ Payment processing (Stripe)
- ✅ Dashboard analytics
- ✅ Email notifications
- ✅ Push notifications (Firebase)
- ✅ Role-based access control
- ✅ Comprehensive error handling
- ✅ API documentation (Swagger/OpenAPI)

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- MongoDB 7.0+
- Redis 7+ (optional, for Celery)
- Docker & Docker Compose (optional)

### Installation

1. **Clone the repository**
```bash
cd backend
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment**
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. **Run with Docker Compose (recommended)**
```bash
docker-compose up -d
```

Or **run manually**:
```bash
# Start MongoDB
mongod --dbpath /path/to/data

# Start Redis (optional)
redis-server

# Run API
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## 📚 API Documentation

Once the server is running, access:

- **Swagger UI**: http://localhost:8000/api/v1/docs
- **ReDoc**: http://localhost:8000/api/v1/redoc
- **OpenAPI JSON**: http://localhost:8000/api/v1/openapi.json

## 🔐 Environment Variables

See `.env.example` for all available configuration options.

### Required Variables

```env
JWT_SECRET_KEY=your-secret-key-here
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
```

### Optional Variables

```env
STRIPE_SECRET_KEY=sk_test_...
FIREBASE_CREDENTIALS_PATH=./firebase-credentials.json
AWS_ACCESS_KEY_ID=...
AWS_SECRET_ACCESS_KEY=...
```

## 📖 API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Login
- `POST /api/v1/auth/refresh` - Refresh access token
- `POST /api/v1/auth/forgot-password` - Request password reset
- `POST /api/v1/auth/reset-password` - Reset password
- `POST /api/v1/auth/logout` - Logout

### Users
- `GET /api/v1/users/me` - Get current user
- `PUT /api/v1/users/me` - Update current user
- `POST /api/v1/users/me/change-password` - Change password
- `DELETE /api/v1/users/me` - Delete account

### Establishments
- `GET /api/v1/establishments` - List establishments
- `POST /api/v1/establishments` - Create establishment
- `GET /api/v1/establishments/{id}` - Get establishment
- `PUT /api/v1/establishments/{id}` - Update establishment
- `DELETE /api/v1/establishments/{id}` - Delete establishment

### Risks
- `GET /api/v1/risks` - List all risks
- `GET /api/v1/risks/{id}` - Get risk details
- `POST /api/v1/risks` - Create risk (admin only)
- `PUT /api/v1/risks/{id}` - Update risk (admin only)

### Alerts
- `GET /api/v1/alerts/establishment/{id}` - List establishment alerts
- `POST /api/v1/alerts/establishment/{id}` - Create alert
- `GET /api/v1/alerts/{id}` - Get alert
- `PUT /api/v1/alerts/{id}/status` - Update alert status
- `PUT /api/v1/alerts/{id}/read` - Mark as read
- `POST /api/v1/alerts/{id}/comments` - Add comment
- `GET /api/v1/alerts/{id}/comments` - Get comments

### Actions
- `GET /api/v1/actions/alert/{id}` - List alert actions
- `POST /api/v1/actions` - Create action
- `GET /api/v1/actions/{id}` - Get action
- `PUT /api/v1/actions/{id}/status` - Update action status
- `PUT /api/v1/actions/{id}` - Update action

### Subscriptions
- `GET /api/v1/subscriptions/me` - Get current subscription
- `POST /api/v1/subscriptions` - Create subscription
- `PUT /api/v1/subscriptions/{id}` - Update subscription
- `POST /api/v1/subscriptions/{id}/renew` - Renew subscription
- `GET /api/v1/subscriptions/{user_id}/payments` - Payment history

### Payments
- `POST /api/v1/payments/stripe/checkout` - Create Stripe checkout
- `GET /api/v1/payments/{id}` - Get payment status
- `POST /api/v1/payments/webhook/stripe` - Stripe webhook

### Dashboard
- `GET /api/v1/dashboard/establishment/{id}` - Get dashboard data

## 🧪 Testing

Run tests:
```bash
pytest
```

Run with coverage:
```bash
pytest --cov=app --cov-report=html
```

## 📦 Project Structure

```
backend/
├── app/
│   ├── models/          # Beanie document models
│   ├── schemas/         # Pydantic schemas
│   ├── routes/          # API endpoints
│   ├── services/        # Business logic
│   ├── middleware/      # Auth & error handling
│   ├── utils/           # Utilities & constants
│   ├── database/        # Database connection
│   ├── config.py        # Configuration
│   └── main.py          # FastAPI application
├── tests/               # Unit & integration tests
├── requirements.txt     # Python dependencies
├── Dockerfile           # Docker image
├── docker-compose.yml   # Docker services
└── README.md           # This file
```

## 🔧 Development

### Code Style

Format code:
```bash
black app/
```

Lint code:
```bash
flake8 app/
```

Type checking:
```bash
mypy app/
```

### Database Seeding

Create sample data:
```bash
python -m app.scripts.seed_database
```

## 🚀 Deployment

### Production Dockerfile

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]
```

### Environment Configuration

Set `APP_ENV=production` and `DEBUG=False` in production.

### Health Checks

- `GET /health` - Health check endpoint
- `GET /` - Service info

## 📄 License

MIT License

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📞 Support

For support, email support@riskmonitor.com
