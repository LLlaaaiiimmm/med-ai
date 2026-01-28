# Risk Monitor Backend API

Backend API for the Risk Monitor mobile application. Built with FastAPI, SQLAlchemy, and PostgreSQL.

## Features

- JWT Authentication with token refresh
- User management
- Establishment management
- Alert system with action tracking
- Firebase Cloud Messaging integration
- RESTful API design

## Technology Stack

- **Framework**: FastAPI (Python 3.x)
- **Database**: PostgreSQL with SQLAlchemy ORM
- **Authentication**: JWT tokens (access + refresh tokens)
- **Password hashing**: bcrypt
- **Deployment**: Docker-ready

## Project Structure

```
backend/
├── app/
│   ├── core/
│   │   ├── config.py          # Configuration settings
│   │   ├── database.py        # Database connection
│   │   └── security.py        # JWT security utilities
│   └── __init__.py
├── models/
│   ├── user.py                # User model
│   ├── establishment.py       # Establishment model
│   ├── alert.py               # Alert model
│   └── action.py              # Action model
├── routes/
│   ├── auth.py                # Authentication endpoints
│   ├── establishments.py      # Establishment management
│   ├── alerts.py              # Alert management
│   ├── actions.py             # Action management
│   └── subscriptions.py       # Subscription management
├── services/                   # Business logic services
├── utils/                      # Helper utilities
├── main.py                     # Application entry point
├── requirements.txt            # Python dependencies
├── .env.example                # Environment variables template
└── README.md                   # This file
```

## Installation

### Prerequisites

- Python 3.8+
- PostgreSQL 12+
- pip package manager

### Setup

1. Clone the repository
2. Navigate to backend directory:
   ```bash
   cd backend
   ```

3. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Create a `.env` file based on `.env.example`:
   ```bash
   cp .env.example .env
   ```

6. Configure environment variables in `.env`:
   ```bash
   DATABASE_URL=postgresql://user:password@localhost:5432/riskmonitor
   SECRET_KEY=your-secret-key-here-at-least-32-characters-long
   JWT_SECRET=your-jwt-secret-here-at-least-32-characters-long
   ```

7. Initialize the database:
   ```bash
   python main.py
   ```

8. Run the development server:
   ```bash
   uvicorn main:app --reload
   ```

## API Endpoints

### Authentication
- `POST /api/v1/auth/login` - User login
- `POST /api/v1/auth/register` - User registration
- `POST /api/v1/auth/forgot-password` - Request password reset
- `POST /api/v1/auth/reset-password` - Reset password using token
- `POST /api/v1/auth/refresh` - Refresh access token

### Establishments
- `GET /api/v1/establishments` - Get all establishments
- `GET /api/v1/establishments/{id}` - Get establishment details
- `POST /api/v1/establishments` - Create establishment
- `PUT /api/v1/establishments/{id}` - Update establishment
- `DELETE /api/v1/establishments/{id}` - Delete establishment

### Alerts
- `GET /api/v1/alerts/{establishment_id}` - Get alerts for establishment
- `GET /api/v1/alerts/details/{id}` - Get alert details
- `POST /api/v1/alerts` - Create alert
- `PUT /api/v1/alerts/{id}/status` - Update alert status
- `PUT /api/v1/alerts/{id}/read` - Mark alert as read
- `POST /api/v1/alerts/{id}/comments` - Add comment to alert

### Actions
- `GET /api/v1/actions/{alert_id}` - Get actions for alert
- `PUT /api/v1/actions/{id}/status` - Update action status

## Development

### Running Tests

```bash
pytest
```

### Database Migrations

```bash
alembic revision --autogenerate -m "Initial migration"
alembic upgrade head
```

### API Documentation

When the server is running, access the interactive API documentation:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_URL` | PostgreSQL connection string | Required |
| `SECRET_KEY` | Application secret key | Required |
| `JWT_SECRET` | JWT signing secret | Required |
| `ALGORITHM` | JWT algorithm | `HS256` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Access token lifetime | `30` |
| `REFRESH_TOKEN_EXPIRE_MINUTES` | Refresh token lifetime | `1440` |
| `CORS_ORIGINS` | Allowed origins for CORS | `[]` |

## Deployment

### Docker Deployment

```bash
# Build image
docker build -t risk-monitor-api .

# Run container
docker run -p 8000:8000 --env-file .env risk-monitor-api
```

### Production Considerations

1. Use a production WSGI server (e.g., gunicorn)
2. Set `DEBUG=False` in production
3. Use environment-specific configuration
4. Enable HTTPS/TLS
5. Set up proper logging
6. Use a reverse proxy (nginx)
7. Implement proper error monitoring

## Contributing

1. Follow PEP 8 style guidelines
2. Add tests for new features
3. Update documentation
4. Use type hints where appropriate

## License

MIT License