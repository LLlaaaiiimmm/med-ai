# Setup Guide

This guide provides detailed instructions for setting up both the backend API and mobile application for local development and production deployment.

## Prerequisites

### Required Software

#### Backend (Python/FastAPI)
- Python 3.8 or higher
- PostgreSQL 12 or higher
- pip (Python package manager)
- virtualenv (recommended)

#### Mobile (Flutter)
- Flutter SDK 3.0 or higher
- Dart SDK
- Android Studio (for Android development)
- Xcode (for iOS development, macOS only)
- Git

#### General Tools
- Git
- Docker (optional, for containerized deployment)
- Postman or similar API testing tool

## Backend Setup

### 1. Environment Preparation

```bash
# Clone the repository
git clone https://github.com/your-org/med-ai.git
cd med-ai

# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Upgrade pip
pip install --upgrade pip
```

### 2. Install Dependencies

```bash
# Install Python packages
pip install -r requirements.txt

# Verify installation
pip list
```

Expected packages:
- fastapi
- uvicorn
- sqlalchemy
- psycopg2-binary
- python-jose
- passlib
- pydantic
- python-dotenv

### 3. Database Setup

#### Option A: Local PostgreSQL Installation

**macOS (using Homebrew):**
```bash
brew install postgresql
brew services start postgresql
```

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install postgresql postgresql-contrib
sudo systemctl start postgresql
```

**Windows:**
Download and install from: https://www.postgresql.org/download/windows/

#### Create Database and User

```bash
# Connect to PostgreSQL
psql -U postgres

# In psql prompt, run:
CREATE DATABASE riskmonitor;
CREATE USER riskmonitor_user WITH PASSWORD 'your_secure_password';
GRANT ALL PRIVILEGES ON DATABASE riskmonitor TO riskmonitor_user;
\q
```

#### Option B: Docker PostgreSQL (Recommended for Development)

```bash
docker run --name riskmonitor-db \
  -e POSTGRES_DB=riskmonitor \
  -e POSTGRES_USER=riskmonitor_user \
  -e POSTGRES_PASSWORD=your_secure_password \
  -p 5432:5432 \
  -d postgres:14
```

### 4. Environment Configuration

```bash
# Copy environment template
cp .env.example .env

# Edit .env file with your configuration
nano .env
```

**Example .env file:**
```env
# Database Configuration
DATABASE_URL=postgresql://riskmonitor_user:your_secure_password@localhost:5432/riskmonitor

# Security Keys (Generate strong random keys)
SECRET_KEY=your-super-secret-key-change-this-in-production-at-least-32-characters
JWT_SECRET=your-jwt-secret-key-change-this-in-production-at-least-32-characters

# CORS Origins
CORS_ORIGINS=http://localhost:3000,http://localhost:8080,http://localhost:8000

# Token Settings (in minutes)
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_MINUTES=1440  # 24 hours

# Application Settings
ENVIRONMENT=development
DEBUG=True

# Rate Limiting
RATE_LIMIT_PER_MINUTE=100
```

**Generate secure keys:**
```bash
# Linux/Mac
openssl rand -hex 32

# Python
python -c "import secrets; print(secrets.token_hex(32))"
```

### 5. Database Initialization

```bash
# Create database tables
python main.py

# Expected output:
# INFO:     Database tables created successfully
```

#### Using Alembic (Database Migrations)

```bash
# Initialize Alembic (if not already initialized)
alembic init alembic

# Create migration
alembic revision --autogenerate -m "Initial migration"

# Apply migration
alembic upgrade head

# Check current version
alembic current
```

### 6. Run Development Server

```bash
# Start FastAPI development server
uvicorn main:app --reload

# With custom host and port
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# With debug logging
uvicorn main:app --reload --log-level debug
```

The API will be available at:
- API: http://localhost:8000
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### 7. Verify Installation

```bash
# Test health endpoint
curl http://localhost:8000/health

# Expected response:
# {"status":"healthy"}

# Test authentication
# First, register a user
```

### 8. Run Tests

```bash
# Install pytest if not already installed
pip install pytest

# Run all tests
pytest

# Run with coverage
pytest --cov=app --cov-report=html

# Run specific test file
pytest tests/test_auth.py
```

## Mobile Application Setup

### 1. Environment Preparation

```bash
# Navigate to mobile directory
cd ../mobile  # from backend directory

# OR from project root
cd med-ai/mobile

# Verify Flutter installation
flutter --version

# Expected output shows Flutter, Dart versions
```

### 2. Install Dependencies

```bash
# Get Flutter packages
flutter pub get

# Expected: Resolving dependencies and downloading packages
```

### 3. Configure Firebase

#### Android Setup

1. Create Firebase project at https://console.firebase.google.com
2. Add Android app:
   - Package name: `com.riskmonitor.app`
   - Download `google-services.json`
   - Place in `android/app/` directory

3. Enable Authentication:
   - Go to Firebase Console > Authentication
   - Enable Email/Password authentication

4. Enable Cloud Messaging:
   - Go to Firebase Console > Cloud Messaging
   - Upload server key to backend configuration

#### iOS Setup

1. In Firebase Console, add iOS app:
   - Bundle ID: `com.riskmonitor.app`
   - Download `GoogleService-Info.plist`
   - Place in `ios/Runner/` directory

2. Open `ios/Runner.xcworkspace` in Xcode
3. Enable Push Notifications capability
4. Generate and upload APNS certificates to Firebase

#### Configure API Endpoints

Edit `lib/core/constants/app_constants.dart`:

```dart
class AppConstants {
  static const String apiBaseUrl = 'http://localhost:8000/api/v1';
  static const String appName = 'Risk Monitor';
  
  // For production:
  // static const String apiBaseUrl = 'https://api.riskmonitor.com/api/v1';
}
```

### 4. Platform-Specific Setup

#### Android Setup

```bash
# Check Android toolchain
flutter doctor

# Expected output should show Android checkmarks

# If Android SDK not found, install Android Studio
# Then run:
flutter config --android-sdk <path-to-android-sdk>

# Accept Android licenses
flutter doctor --android-licenses
```

#### iOS Setup (macOS Only)

```bash
# Check iOS toolchain
flutter doctor

# Open iOS project in Xcode
cd ios
open Runner.xcworkspace

# In Xcode, sign the project
# Team: Select your Apple Developer account

# Return to mobile directory
cd ..
```

### 5. Run the Application

```bash
# List available devices
flutter devices

# Run on connected device
flutter run

# Run on specific device
flutter run -d <device-id>

# Run with debugging
flutter run --debug

# Run with hot reload (automatic)
flutter run --hot
```

### 6. Common Flutter Commands

```bash
# Clean build artifacts
flutter clean

# Get packages
flutter pub get

# Upgrade packages
flutter pub upgrade

# Check for issues
flutter doctor

# Analyze code
flutter analyze

# Format code
flutter format .

# Run tests
flutter test

# Build for release
# Android
flutter build apk --release

# iOS
flutter build ios --release

# Web (if enabled)
flutter build web --release
```

## Testing

### Backend Testing

```bash
cd backend

# Install test dependencies
pip install pytest pytest-asyncio httpx

# Run tests
pytest

# Run with verbose output
pytest -v

# Run specific test
pytest tests/test_auth.py::test_login

# Run with coverage
pytest --cov=app tests/
```

### Mobile Testing

```bash
cd mobile

# Run all tests
flutter test

# Run specific test
flutter test test/unit/models/user_test.dart

# Run widget tests
flutter test test/widget/

# Run integration tests
flutter test test/integration/

# Generate coverage
flutter test --coverage
genhtml coverage/lcov.info -o coverage/html
```

## Docker Setup (Optional)

### Backend Docker Setup

```bash
cd backend

# Build Docker image
docker build -t med-ai-backend .

# Run with Docker Compose (includes database)
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

### Docker Compose File Example

Create `docker-compose.yml` in project root:

```yaml
version: '3.8'

services:
  postgres:
    image: postgres:14
    environment:
      POSTGRES_DB: riskmonitor
      POSTGRES_USER: riskmonitor_user
      POSTGRES_PASSWORD: secure_password
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data

  backend:
    build: ./backend
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://riskmonitor_user:secure_password@postgres:5432/riskmonitor
      - SECRET_KEY=your-secret-key
      - JWT_SECRET=your-jwt-secret
    depends_on:
      - postgres
    volumes:
      - ./backend:/app

volumes:
  postgres_data:
```

## Production Deployment

### Backend Production Checklist

1. **Security**
   - [ ] Change all default passwords
   - [ ] Use strong JWT secrets
   - [ ] Enable HTTPS/TLS
   - [ ] Set up firewall rules
   - [ ] Configure rate limiting
   - [ ] Enable CORS properly

2. **Database**
   - [ ] Use managed database service (RDS, Cloud SQL)
   - [ ] Enable backups
   - [ ] Setup read replicas
   - [ ] Configure connection pooling
   - [ ] Monitor disk usage

3. **Application**
   - [ ] Use production WSGI server (gunicorn)
   - [ ] Disable debug mode
   - [ ] Configure proper logging
   - [ ] Set up error tracking (Sentry)
   - [ ] Health check endpoint
   - [ ] Set up monitoring (Prometheus/Grafana)

4. **Deployment**
   - [ ] Use containerization (Docker)
   - [ ] CI/CD pipeline
   - [ ] Blue-green deployment
   - [ ] Auto-scaling configuration

### Mobile Production Checklist

1. **Code Quality**
   - [ ] Run `flutter analyze` with no issues
   - [ ] All tests passing
   - [ ] Code formatted with `flutter format`
   - [ ] Remove debug prints

2. **Configuration**
   - [ ] Update API base URL to production
   - [ ] Configure production Firebase project
   - [ ] Update app version in `pubspec.yaml`
   - [ ] Configure app signing

3. **Testing**
   - [ ] Test on multiple devices
   - [ ] Test on different screen sizes
   - [ ] Performance testing
   - [ ] Memory leak testing
   - [ ] Network failure handling

4. **Build & Release**
   - [ ] Build release version
   - [ ] Test release build thoroughly
   - [ ] Create store listings
   - [ ] Upload to Google Play/App Store
   - [ ] Update screenshots and descriptions

## Troubleshooting

### Backend Issues

**Problem: "Unable to connect to database"**
- Verify PostgreSQL is running: `pg_isready -h localhost`
- Check connection string in `.env`
- Ensure database exists: `psql -l`
- Verify user has permissions

**Problem: "Module not found"**
- Run `pip install -r requirements.txt`
- Verify virtual environment is activated
- Check Python path: `which python`

**Problem: "Port 8000 already in use"**
- Find process: `lsof -i :8000`
- Kill process: `kill -9 <PID>`
- Or use different port: `uvicorn main:app --reload --port 8001`

### Mobile Issues

**Problem: "Flutter doctor shows issues"**
- Run `flutter doctor --android-licenses`
- Install Android SDK properly
- Verify Xcode installation (macOS)

**Problem: "Build failed"**
- Run `flutter clean`
- Run `flutter pub get`
- Check for syntax errors
- Verify Firebase configuration

**Problem: "API calls fail"**
- Verify backend is running
- Check API URL in constants
- Test with curl/Postman first
- Check CORS configuration

## Getting Help

- Check the troubleshooting section above
- Review API documentation at `/docs`
- Check logs for error messages
- Create an issue on GitHub
- Contact development team

---

**Next Steps**: After setup, proceed to:
1. Review [API Documentation](API.md) for endpoint details
2. Review [Architecture Overview](ARCHITECTURE.md) for system design
3. Start building features or integrate with your application