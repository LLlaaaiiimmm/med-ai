# Med-AI: Risk Monitor

A comprehensive risk monitoring platform for lounge bar and hookah lounge owners to track regulatory, financial, and operational risks with real-time alerts and insights.

## 🏗️ Project Structure

This is a monorepo containing both the mobile application and backend API for the Risk Monitor platform.

```
med-ai/
├── backend/           # FastAPI backend service
├── mobile/            # Flutter mobile application
└── docs/              # Documentation
```

## 📱 Mobile Application

Cross-platform mobile app built with Flutter for iOS and Android devices.

### Features
- User authentication and profile management
- Establishment management system
- Real-time risk alerts and notifications
- Subscription management
- Multi-language support (Russian/English)
- Push notifications via Firebase
- Dark/light theme support

### Tech Stack
- **Framework**: Flutter (Dart)
- **State Management**: GetX
- **HTTP Client**: Dio
- **Storage**: Flutter Secure Storage, SharedPreferences
- **Push Notifications**: Firebase Cloud Messaging

### Getting Started

1. **Prerequisites**
   - Flutter SDK (3.x+)
   - Dart SDK
   - Android Studio or Xcode
   - Git

2. **Setup**
   ```bash
   cd med-ai/mobile
   flutter pub get
   ```

3. **Configure Firebase**
   - Add `google-services.json` for Android
   - Add `GoogleService-Info.plist` for iOS
   - See [Firebase Setup Guide](docs/FIREBASE_SETUP.md)

4. **Run**
   ```bash
   flutter run
   ```

5. **Build**
   ```bash
   # Android
   flutter build apk --release
   
   # iOS
   flutter build ios --release
   cd ios && pod install && cd ..
   ```

## 🔧 Backend API

RESTful API built with Python and FastAPI, providing authentication, data management, and business logic.

### Features
- JWT authentication with token refresh
- User and subscription management
- Establishment and alert management
- action tracking system
- PostgreSQL database
- RESTful API design

### Tech Stack
- **Framework**: FastAPI (Python 3.x)
- **Database**: PostgreSQL with SQLAlchemy ORM
- **Authentication**: JWT tokens
- **Migrations**: Alembic
- **Password Hashing**: bcrypt

### Getting Started

1. **Prerequisites**
   - Python 3.8+
   - PostgreSQL 12+
   - pip package manager

2. **Setup**
   ```bash
   cd med-ai/backend
   
   # Create virtual environment
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   
   # Install dependencies
   pip install -r requirements.txt
   
   # Configure environment
   cp .env.example .env
   # Edit .env with your database credentials
   ```

3. **Database Setup**
   ```bash
   # Create database tables
   python main.py
   
   # Or use Alembic migrations
   alembic revision --autogenerate -m "Initial migration"
   alembic upgrade head
   ```

4. **Run Development Server**
   ```bash
   uvicorn main:app --reload
   ```

5. **API Documentation**
   - Swagger UI: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

### Configuration

Create a `.env` file in the backend directory:

```bash
DATABASE_URL=postgresql://user:password@localhost:5432/riskmonitor
SECRET_KEY=your-secret-key-here-at-least-32-characters-long
JWT_SECRET=your-jwt-secret-here-at-least-32-characters-long
CORS_ORIGINS=http://localhost:3000
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_MINUTES=1440
```

## 📚 Documentation

- [API Documentation](docs/API.md) - Complete API endpoint reference
- [Architecture Overview](docs/ARCHITECTURE.md) - System architecture and design decisions
- [Setup Guide](docs/SETUP.md) - Detailed setup instructions for both backend and mobile
- [Firebase Setup](docs/FIREBASE_SETUP.md) - Mobile notifications configuration

## 🔑 Key Features

### Risk Categories
- Regulatory (licenses, permits, inspections)
- Financial (payments, taxes, reporting)
- Supply (inventory, vendors)
- Reputation (reviews, compliance)
- License Management

### Alert System
- Real-time notifications
- Priority levels (high, medium, low)
- Status tracking (active, completed, closed)
- Action items and deadlines
- Comment system

### Subscription Management
- Multiple pricing tiers
- Payment history tracking
- Subscription renewal system
- Grace period handling

## 🛠️ Development

### Running Tests

**Mobile Tests:**
```bash
cd med-ai/mobile
flutter test
```

**Backend Tests:**
```bash
cd med-ai/backend
pytest
```

### Code Quality

**Mobile:**
```bash
flutter analyze
flutter format .
```

**Backend:**
```bash
black .
flake8 .
mypy .
```

## 🚀 Deployment

### Backend Deployment

1. **Environment Setup**
   ```bash
   export DATABASE_URL="..."
   export SECRET_KEY="..."
   export JWT_SECRET="..."
   ```

2. **Production Server**
   ```bash
   gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
   ```

3. **Docker**
   ```bash
   docker build -t med-ai-backend med-ai/backend
   docker run -p 8000:8000 --env-file .env med-ai-backend
   ```

### Mobile Deployment

1. **Android:**
   ```bash
   flutter build apk --release --obfuscate --split-debug-info=symbols
   ```

2. **iOS:**
   ```bash
   flutter build ios --release
   ```

## 📊 API Base URL

Production: `https://api.riskmonitor.com/api/v1`

Development: `http://localhost:8000/api/v1`

## 🤝 Contributing

1. Follow the existing code style and patterns
2. Write tests for new features
3. Update documentation
4. Submit pull requests to main branch

## 📄 License

MIT License - see LICENSE file for details

## 🔗 Links

- **Repository**: https://github.com/your-org/med-ai
- **Issues**: https://github.com/your-org/med-ai/issues
- **Documentation**: https://docs.riskmonitor.com
- **Support**: support@riskmonitor.com

---

Built with ❤️ for lounge bar and hookah lounge owners