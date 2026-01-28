# Med-AI System Architecture

## Overview

Med-AI is a comprehensive risk monitoring platform designed for lounge bar and hookah lounge owners. The system provides real-time alerts, establishment management, and subscription services through a mobile-first approach.

## System Components

### 1. Mobile Application (Flutter)

**Architecture**: MVVM with GetX state management

**Key Components**:
- **Controllers**: Handle business logic and state management
  - `AuthController`: User authentication and session management
  - `EstablishmentController`: CRUD operations for establishments
  - `AlertController`: Alert management and notifications
  - `SubscriptionController`: Subscription and payment handling
  - `SettingsController`: User preferences and app configuration

- **Views**: UI screens organized by feature
  - Authentication: Login, Register, Forgot Password
  - Establishments: List, Detail, Create/Edit forms
  - Alerts: Alert list, details, actions, comments
  - Profile: User profile, settings, subscription

- **Models**: Data structures for API communication
  - User, Establishment, Alert, Action, Subscription, Payment

- **Services**: External communication layer
  - `ApiService`: HTTP client with interceptors for auth
  - `StorageService`: Secure and persistent storage
  - `NotificationService`: Push notifications via Firebase

**Key Features**:
- JWT token management with automatic refresh
- Offline capability with cached data
- Real-time push notifications
- Multi-language support (i18n)
- Theme switching (light/dark)
- Form validation and error handling

### 2. Backend API (FastAPI)

**Architecture**: Layered architecture with dependency injection

**Key Components**:
- **Routes**: API endpoint definitions
  - Authentication routes (login, register, password reset)
  - Establishment management
  - Alert and action management
  - Subscription and payment handling

- **Models**: SQLAlchemy ORM models
  - User model with subscription tracking
  - Establishment with license management
  - Alert with priority and status tracking
  - Action model for task management

- **Services**: Business logic layer
  - Authentication service with JWT
  - Alert generation and management
  - Subscription validation and renewal
  - Notification service

- **Middleware**: Cross-cutting concerns
  - Authentication/Authorization
  - Error handling
  - Rate limiting
  - CORS handling

**Key Features**:
- RESTful API design
- JWT-based authentication
- Role-based access control (RBAC)
- Rate limiting (100 req/min per user)
- Input validation with Pydantic
- Database migrations with Alembic

### 3. Database (PostgreSQL)

**Schema Design**:

```sql
-- Users Table
users (
  id UUID PRIMARY KEY,
  email VARCHAR(255) UNIQUE NOT NULL,
  hashed_password VARCHAR(255) NOT NULL,
  first_name VARCHAR(100),
  last_name VARCHAR(100),
  is_active BOOLEAN DEFAULT TRUE,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW(),
  subscription_expiry TIMESTAMP
)

-- Establishments Table
establishments (
  id UUID PRIMARY KEY,
  user_id UUID REFERENCES users(id),
  name VARCHAR(255) NOT NULL,
  address TEXT,
  phone VARCHAR(20),
  description TEXT,
  licenses JSONB,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
)

-- Alerts Table
alerts (
  id UUID PRIMARY KEY,
  establishment_id UUID REFERENCES establishments(id),
  type VARCHAR(50), -- regulatory, financial, supply, reputation, license
  title VARCHAR(255) NOT NULL,
  description TEXT,
  status VARCHAR(20) DEFAULT 'active',
  priority VARCHAR(20) DEFAULT 'medium',
  is_read BOOLEAN DEFAULT FALSE,
  created_at TIMESTAMP DEFAULT NOW(),
  due_date TIMESTAMP,
  updated_at TIMESTAMP DEFAULT NOW()
)

-- Actions Table
actions (
  id UUID PRIMARY KEY,
  alert_id UUID REFERENCES alerts(id),
  title VARCHAR(255) NOT NULL,
  description TEXT,
  status VARCHAR(20) DEFAULT 'pending',
  priority VARCHAR(20) DEFAULT 'medium',
  deadline TIMESTAMP,
  completed_at TIMESTAMP,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
)
```

## Data Flow

### 1. User Authentication Flow

```
User → Mobile App → API Login Endpoint
    ↓
API validates credentials → Generates JWT tokens
    ↓
Mobile App stores tokens securely → Stores in Flutter Secure Storage
    ↓
Subsequent requests include access token
    ↓
Token expires → Use refresh token to get new access token
```

### 2. Alert Generation Flow

```
Scheduled Job / Event → Alert Service
    ↓
Business Logic Evaluates Risk Factors
    ↓
Creates Alert Record in Database
    ↓
Push Notification Sent (Firebase)
    ↓
Mobile App Receives and Displays Alert
    ↓
User Takes Action → Updates Status
```

### 3. Subscription Flow

```
User Subscribes → Payment Gateway (Stripe/PayPal)
    ↓
Payment Confirmed → Update Subscription in Database
    ↓
Set subscription_expiry date
    ↓
Grace Period Monitoring
    ↓
Renewal Reminders via Push Notifications
```

## Security Architecture

### Authentication & Authorization
- **JWT Tokens**: HS256 algorithm for access and refresh tokens
- **Token Storage**: Secure storage on mobile, HTTP-only cookies for web
- **Password Hashing**: bcrypt with salt rounds
- **Rate Limiting**: 100 requests per minute per user
- **CORS**: Configured for mobile app origins only

### Data Security
- **Database**: Encrypted at rest (PostgreSQL)
- **API**: HTTPS/TLS 1.3 in production
- **PII**: Encrypted sensitive fields
- **Input Validation**: Pydantic models for request validation

### Compliance
- **GDPR**: User data export and deletion support
- **PCI Compliance**: Payment processing via Stripe
- **Audit Logging**: All critical actions logged

## Scalability Considerations

### 1. Horizontal Scaling
- Stateless API design
- JWT-based authentication (no session affinity)
- Database read replicas for queries
- Redis caching for frequently accessed data

### 2. Vertical Scaling
- Efficient database indexing
- Query optimization
- Background job processing (Celery)
- Connection pooling

### 3. Performance Optimizations
- Database query optimization
- Response caching
- CDN for static assets
- Image compression and optimization

## Monitoring & Observability

### Logging
- Structured JSON logging
- Log levels: ERROR, WARN, INFO, DEBUG
- Request/Response logging
- Error tracking with context

### Metrics
- API request latency
- Database query performance
- User authentication patterns
- Alert generation stats
- Subscription renewal rates

### Error Tracking
- Sentry integration for crash reporting
- Custom error handlers
- User-friendly error messages
- Alerting for critical errors

## Deployment Architecture

### Development Environment
- Local PostgreSQL database
- FastAPI development server
- Flutter development build
- Ngrok for mobile testing with local API

### Production Environment
- **Backend**: Gunicorn + Uvicorn workers
- **Database**: PostgreSQL with read replicas
- **Load Balancer**: Nginx/Traefik
- **SSL/TLS**: Let's Encrypt certificates
- **Container**: Docker with multi-stage builds

### CI/CD Pipeline
1. **Build**: Automated builds on git push
2. **Test**: Unit and integration tests
3. **Security**: Dependency vulnerability scanning
4. **Deploy**: Automated deployment to staging/production

## Third-Party Integrations

### Firebase Cloud Messaging
- Push notifications for new alerts
- Topic-based notifications
- Silent notifications for data sync

### Payment Gateway (Stripe)
- Subscription management
- Recurring payments
- Payment method management
- Invoice handling

### Email Service (SendGrid/AWS SES)
- Password reset emails
- Subscription notifications
- Marketing communications
- Transactional emails

## Future Enhancements

### Near Term (3-6 months)
- Web dashboard for desktop access
- Advanced analytics and reporting
- Multi-establishment user management
- Enhanced notification preferences

### Medium Term (6-12 months)
- AI-powered risk prediction
- Integration with government APIs
- Multi-language expansion
- Offline-first mobile experience

### Long Term (12+ months)
- Predictive maintenance alerts
- Vendor integration ecosystem
- White-label solution
- Enterprise features (SSO, RBAC)

## Technical Debt & Considerations

### Current Technical Debt
- Alert generation logic is synchronous - consider async workers
- No database read replicas yet
- Limited caching implementation
- Basic analytics setup

### Migration Strategy
- Database migrations via Alembic
- Zero-downtime deployments
- Feature flags for gradual rollouts
- Backup and restore procedures

## Development Guidelines

### Code Standards
- **Backend**: Follow PEP 8, use type hints
- **Frontend**: Follow Flutter style guide
- **API**: RESTful principles with consistent naming
- **Database**: Use migrations, avoid raw SQL

### Testing Strategy
- **Unit Tests**: Business logic and utilities
- **Integration Tests**: API endpoints
- **End-to-End**: Critical user flows
- **Performance**: Load testing for APIs

---

**Last Updated**: January 2024
**Document Version**: 1.0.0