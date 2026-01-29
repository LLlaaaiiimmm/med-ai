# Risk Monitor - Complete Project

A comprehensive risk management system for lounge bars and hookah lounges.

## 🎯 Project Components

1. **Flutter Mobile App** (iOS/Android) - Client application
2. **FastAPI Backend** (NEW!) - Server-side with MongoDB

---

## 🚀 Backend API - Fully Implemented!

✅ **Production-ready backend API is now available!**

### Quick Start Backend

```bash
cd backend
./quickstart.sh
```

Backend will be available at: http://localhost:8000

### Backend Documentation
- [Backend README](backend/README.md) - Main documentation
- [API Guide](backend/API_GUIDE.md) - Complete API reference  
- [Flutter Integration](backend/FLUTTER_INTEGRATION.md) - Integration guide
- [Deployment Guide](backend/DEPLOYMENT.md) - Deployment instructions
- [Backend Info](BACKEND_INFO.md) - General information

### Backend Features
- ✅ 46+ API endpoints
- ✅ JWT Authentication (Access + Refresh tokens)
- ✅ MongoDB database with Beanie ORM
- ✅ Email notifications (SMTP)
- ✅ Push notifications (Firebase)
- ✅ Stripe payment integration
- ✅ Dashboard analytics
- ✅ Docker & Docker Compose
- ✅ CI/CD pipeline (GitHub Actions)
- ✅ Swagger/OpenAPI documentation
- ✅ Unit & integration tests
- ✅ Production-ready

### Demo Login
- Email: `demo@riskmonitor.com`
- Password: `demo123456`

---

## 📱 Flutter Mobile App

### Features

#### Authentication
- User registration and login
- Password recovery
- JWT token authentication with refresh token support
- Secure token storage (Flutter Secure Storage)

#### Dashboard
- Overview of all establishments
- Summary of active alerts and pending actions
- Quick access to establishment details

#### Establishments Management
- Add, edit, and delete establishments
- Track licenses and other documentation
- View active risks and pending actions per establishment

#### Alerts & Risks
- Real-time alerts for various risk categories:
  - Regulatory risks
  - Financial risks
  - Supply chain issues
  - Reputation risks
  - License issues
- Alert filtering and sorting
- Detailed alert information with recommended actions
- Comments on alerts

#### Actions
- Track recommended actions to mitigate risks
- Mark actions as completed
- View action history and deadlines
- Priority-based action management

#### Subscription Management
- Monthly and yearly subscription plans
- Payment method integration (Card, Apple Pay, Google Pay)
- Payment history tracking
- Subscription renewal
- Stripe integration

#### Settings
- Language selection (Russian/English)
- Dark/Light/System theme
- Push notification management
- Profile management

---

## 🛠️ Tech Stack

### Frontend (Flutter)
- **Framework**: Flutter 3.x
- **State Management**: GetX
- **HTTP Client**: Dio
- **Storage**: SharedPreferences, Flutter Secure Storage
- **Push Notifications**: Firebase Cloud Messaging
- **Localization**: flutter_localizations

### Backend (FastAPI)
- **Framework**: FastAPI 0.109.0
- **Database**: MongoDB 7.0
- **ORM**: Beanie 1.24.0 (async)
- **Auth**: JWT (PyJWT 2.8.0)
- **Email**: aiosmtplib 3.0.1
- **Payments**: Stripe 7.11.0
- **Push**: Firebase Admin SDK 6.4.0
- **Testing**: Pytest 7.4.4
- **Docker**: Multi-stage builds

---

## 🚀 Getting Started

### Prerequisites

#### For Flutter App:
- Flutter SDK 3.0+
- Dart SDK 3.0+
- Android Studio / Xcode
- iOS Simulator / Android Emulator

#### For Backend:
- Python 3.11+
- MongoDB 7.0+
- Docker & Docker Compose (optional)

### Setup Flutter App

1. **Install dependencies**
   ```bash
   flutter pub get
   ```

2. **iOS setup** (macOS only)
   ```bash
   cd ios && pod install && cd ..
   ```

3. **Configure Firebase**
   - Add `google-services.json` to `android/app/`
   - Add `GoogleService-Info.plist` to `ios/Runner/`
   - See [FIREBASE_SETUP.md](FIREBASE_SETUP.md) for details

4. **Run the app**
   ```bash
   flutter run
   ```

### Setup Backend

1. **Using Quick Start Script** (Recommended)
   ```bash
   cd backend
   ./quickstart.sh
   ```

2. **Manual Setup**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   cp .env.example .env
   # Edit .env with your configuration
   uvicorn app.main:app --reload
   ```

3. **Using Docker**
   ```bash
   cd backend
   docker-compose up -d
   ```

4. **Seed database** (optional)
   ```bash
   python -m app.scripts.seed_database
   ```

---

## 📚 Project Structure

```
risk-monitor/
├── lib/                          # Flutter application
│   ├── config/                   # Routes and bindings
│   ├── core/                     # Themes, constants, utilities
│   ├── data/                     # Models, repositories, services
│   ├── presentation/             # UI, controllers, widgets
│   ├── l10n/                     # Localization
│   └── main.dart                 # Entry point
│
├── backend/                      # FastAPI Backend (NEW!)
│   ├── app/
│   │   ├── models/              # Beanie document models
│   │   ├── schemas/             # Pydantic schemas
│   │   ├── routes/              # API endpoints
│   │   ├── services/            # Business logic
│   │   ├── middleware/          # Auth, error handling
│   │   ├── utils/               # Utilities
│   │   ├── database/            # Database connection
│   │   ├── scripts/             # Utility scripts
│   │   └── main.py              # FastAPI application
│   ├── tests/                   # Unit & integration tests
│   ├── nginx/                   # Nginx configuration
│   ├── .github/workflows/       # CI/CD pipelines
│   ├── docker-compose.yml       # Development setup
│   ├── Dockerfile               # Docker image
│   ├── requirements.txt         # Python dependencies
│   ├── Makefile                # Development commands
│   └── README.md               # Backend documentation
│
├── android/                      # Android native code
├── ios/                          # iOS native code
├── test/                         # Flutter tests
├── API_DOCUMENTATION.md          # API specs for Flutter
├── FEATURES_CHECKLIST.md         # Feature checklist
├── FIREBASE_SETUP.md             # Firebase setup guide
├── BACKEND_INFO.md              # Backend information
├── PROJECT_SUMMARY.md           # Project summary
└── README.md                     # This file
```

---

## 🔐 Security

### Frontend
- Secure token storage with Flutter Secure Storage
- JWT refresh token mechanism
- Input validation
- HTTPS enforcement

### Backend
- JWT tokens (Access + Refresh)
- Password hashing (bcrypt)
- CORS configuration
- Rate limiting (60 req/min)
- Request validation (Pydantic)
- Role-based access control
- SQL/NoSQL injection prevention

---

## 🧪 Testing

### Flutter Tests
```bash
flutter test
```

### Backend Tests
```bash
cd backend
pytest --cov=app
```

### Integration Testing
- Postman collection available: `backend/postman_collection.json`
- API documentation: http://localhost:8000/api/v1/docs

---

## 📖 API Documentation

### Endpoints

#### Authentication
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Login
- `POST /api/v1/auth/refresh` - Refresh access token
- `POST /api/v1/auth/forgot-password` - Request password reset
- `POST /api/v1/auth/reset-password` - Reset password

#### Users
- `GET /api/v1/users/me` - Get current user
- `PUT /api/v1/users/me` - Update profile
- `POST /api/v1/users/me/change-password` - Change password

#### Establishments
- `GET /api/v1/establishments` - List establishments
- `POST /api/v1/establishments` - Create establishment
- `GET /api/v1/establishments/{id}` - Get establishment
- `PUT /api/v1/establishments/{id}` - Update establishment
- `DELETE /api/v1/establishments/{id}` - Delete establishment

#### Risks
- `GET /api/v1/risks` - List all risks
- `GET /api/v1/risks/{id}` - Get risk details

#### Alerts
- `GET /api/v1/alerts/establishment/{id}` - List alerts
- `POST /api/v1/alerts/establishment/{id}` - Create alert
- `GET /api/v1/alerts/{id}` - Get alert
- `PUT /api/v1/alerts/{id}/status` - Update status
- `POST /api/v1/alerts/{id}/comments` - Add comment

#### Actions
- `GET /api/v1/actions/alert/{id}` - List actions
- `POST /api/v1/actions` - Create action
- `PUT /api/v1/actions/{id}/status` - Update status

#### Subscriptions
- `GET /api/v1/subscriptions/me` - Get subscription
- `POST /api/v1/subscriptions` - Create subscription
- `POST /api/v1/subscriptions/{id}/renew` - Renew subscription

#### Payments
- `POST /api/v1/payments/stripe/checkout` - Create Stripe checkout
- `GET /api/v1/payments/{id}` - Get payment details

#### Dashboard
- `GET /api/v1/dashboard/establishment/{id}` - Get dashboard data

Full API documentation: http://localhost:8000/api/v1/docs

---

## 🚢 Deployment

### Backend Deployment

**Docker Compose (Production):**
```bash
cd backend
docker-compose -f docker-compose.prod.yml up -d
```

**Cloud Platforms:**
- AWS ECS/Fargate
- Google Cloud Run
- DigitalOcean App Platform
- Heroku
- Railway

See [DEPLOYMENT.md](backend/DEPLOYMENT.md) for detailed instructions.

### Flutter App Deployment

**Android:**
```bash
flutter build apk --release
flutter build appbundle --release
```

**iOS:**
```bash
flutter build ios --release
```

Upload to Google Play Store and Apple App Store.

---

## 🔗 Integration

### Connecting Flutter App to Backend

1. Update API base URL in `lib/core/constants/app_constants.dart`:
   ```dart
   static const String baseUrl = 'http://your-backend-url/api/v1';
   ```

2. Configure CORS in backend `.env`:
   ```env
   CORS_ORIGINS=["https://your-app-domain.com"]
   ```

3. Test integration:
   - Start backend: `cd backend && docker-compose up`
   - Run Flutter app: `flutter run`
   - Login with demo credentials

See [FLUTTER_INTEGRATION.md](backend/FLUTTER_INTEGRATION.md) for details.

---

## 📊 Statistics

### Flutter App
- ~50 Dart files
- ~5,000+ lines of code
- 8 main screens
- 15+ reusable widgets
- 2 languages (RU/EN)

### Backend
- ~70 files
- ~4,100+ lines of Python code
- 46+ API endpoints
- 7 data models
- 5 services
- Unit & integration tests

---

## 🤝 Contributing

See [CONTRIBUTING.md](backend/CONTRIBUTING.md) for contribution guidelines.

---

## 📝 License

MIT License - see [LICENSE](backend/LICENSE) file

---

## 📞 Support

- Email: support@riskmonitor.com
- GitHub Issues: For bug reports and feature requests
- Documentation: See respective README files

---

## ✅ Production Readiness

### Flutter App: ✅ Ready
- All core features implemented
- UI/UX polished
- Localization ready
- Tests written
- Ready for app stores

### Backend API: ✅ Ready
- All endpoints implemented
- Tests written
- Docker ready
- Documentation complete
- CI/CD configured

---

## 🎉 Getting Started Now!

### Start Backend:
```bash
cd backend && ./quickstart.sh
```

### Start Flutter App:
```bash
flutter run
```

### Login:
- Email: `demo@riskmonitor.com`
- Password: `demo123456`

---

**Enjoy using Risk Monitor! 🚀**
