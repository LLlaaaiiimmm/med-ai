# Flutter Integration Guide

This guide explains how to integrate the Risk Monitor Flutter app with this backend API.

## 🔧 Configuration

### 1. Update Flutter App API Base URL

In your Flutter app, update the API base URL in `lib/core/constants/app_constants.dart`:

```dart
class ApiConstants {
  // Development
  static const String baseUrl = 'http://localhost:8000/api/v1';
  
  // Production
  // static const String baseUrl = 'https://api.riskmonitor.com/api/v1';
}
```

### 2. API Endpoints Mapping

The backend endpoints match the Flutter app's expected structure:

| Flutter App Endpoint | Backend Endpoint | Method |
|---------------------|------------------|--------|
| `/auth/register` | `/auth/register` | POST |
| `/auth/login` | `/auth/login` | POST |
| `/auth/refresh` | `/auth/refresh` | POST |
| `/users/me` | `/users/me` | GET |
| `/establishments` | `/establishments` | GET |
| `/risks` | `/risks` | GET |
| `/alerts/establishment/:id` | `/alerts/establishment/{id}` | GET |
| `/actions/alert/:id` | `/actions/alert/{id}` | GET |
| `/subscriptions/me` | `/subscriptions/me` | GET |
| `/dashboard/establishment/:id` | `/dashboard/establishment/{id}` | GET |

## 🔐 Authentication Flow

### 1. Register/Login

**Flutter (ApiService):**
```dart
Future<Map<String, dynamic>> login(String email, String password) async {
  final response = await dio.post(
    '/auth/login',
    data: {'email': email, 'password': password},
  );
  
  // Save tokens
  await _storageService.saveAccessToken(response.data['access_token']);
  await _storageService.saveRefreshToken(response.data['refresh_token']);
  
  return response.data;
}
```

**Backend Response:**
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "token_type": "bearer",
  "user": {
    "id": "507f1f77bcf86cd799439011",
    "email": "user@example.com",
    "name": "John Doe",
    "role": "owner",
    "status": "active"
  }
}
```

### 2. Token Refresh

**Flutter (ApiService interceptor):**
```dart
dio.interceptors.add(InterceptorsWrapper(
  onError: (error, handler) async {
    if (error.response?.statusCode == 401) {
      // Try to refresh token
      final refreshToken = await _storageService.getRefreshToken();
      final response = await dio.post('/auth/refresh', 
        data: {'refresh_token': refreshToken}
      );
      
      // Save new access token
      await _storageService.saveAccessToken(response.data['access_token']);
      
      // Retry original request
      return handler.resolve(await _retry(error.requestOptions));
    }
    return handler.next(error);
  },
));
```

## 📊 Data Models

### User Model

**Flutter:**
```dart
class User {
  final String id;
  final String email;
  final String name;
  final String? phone;
  final String? companyName;
  final String role;
  final String status;
}
```

**Backend Response:**
```json
{
  "id": "507f1f77bcf86cd799439011",
  "email": "user@example.com",
  "name": "John Doe",
  "phone": "+79001234567",
  "company_name": "My Lounge",
  "role": "owner",
  "status": "active",
  "created_at": "2024-01-15T10:30:00Z",
  "settings": {
    "language": "ru",
    "notifications_enabled": true,
    "theme": "dark"
  }
}
```

### Alert Model

**Flutter:**
```dart
class Alert {
  final String id;
  final String establishmentId;
  final String riskId;
  final String title;
  final String description;
  final String status;
  final String priority;
  final bool isRead;
  final DateTime createdAt;
  final DateTime? dueDate;
}
```

**Backend Response:**
```json
{
  "id": "507f1f77bcf86cd799439011",
  "establishment_id": "507f1f77bcf86cd799439012",
  "risk_id": "507f1f77bcf86cd799439013",
  "title": "License Expiring Soon",
  "description": "Your license will expire in 30 days",
  "status": "active",
  "priority": "high",
  "is_read": false,
  "created_at": "2024-01-29T10:00:00Z",
  "due_date": "2024-02-15T00:00:00Z",
  "comments": []
}
```

## 🚀 Example Integration

### 1. Create Alert

**Flutter Controller:**
```dart
class AlertController extends GetxController {
  final ApiService _apiService = Get.find();
  
  Future<void> createAlert(String establishmentId, AlertCreate alertData) async {
    try {
      final response = await _apiService.post(
        '/alerts/establishment/$establishmentId',
        data: alertData.toJson(),
      );
      
      // Handle success
      Get.snackbar('Success', 'Alert created successfully');
    } catch (e) {
      // Handle error
      Get.snackbar('Error', e.toString());
    }
  }
}
```

### 2. Get Dashboard Data

**Flutter:**
```dart
Future<Dashboard> getDashboard(String establishmentId) async {
  final response = await _apiService.get(
    '/dashboard/establishment/$establishmentId',
  );
  
  return Dashboard.fromJson(response.data);
}
```

**Backend Response:**
```json
{
  "establishment_id": "507f1f77bcf86cd799439011",
  "establishment_name": "Golden Lounge",
  "active_alerts_count": 5,
  "completed_alerts_count": 12,
  "pending_actions_count": 3,
  "recent_alerts": [...],
  "pending_actions": [...],
  "risk_summary": [...]
}
```

## 🔄 Pagination

**Flutter:**
```dart
Future<List<Alert>> getAlerts(String establishmentId, {int page = 1}) async {
  final response = await _apiService.get(
    '/alerts/establishment/$establishmentId',
    queryParameters: {'page': page, 'page_size': 10},
  );
  
  final alerts = (response.data['items'] as List)
      .map((json) => Alert.fromJson(json))
      .toList();
  
  return alerts;
}
```

## 🔔 Push Notifications

### Setup FCM Token

**Flutter:**
```dart
final fcmToken = await FirebaseMessaging.instance.getToken();

// Send token to backend
await _apiService.post('/users/fcm-token', data: {'token': fcmToken});
```

**Backend sends notifications via Firebase Admin SDK when:**
- New alert is created
- Action deadline approaching
- License expiring soon

## 🧪 Testing with Flutter

### 1. Start Backend

```bash
cd backend
docker-compose up -d
```

### 2. Seed Test Data

```bash
docker-compose exec api python -m app.scripts.seed_database
```

### 3. Run Flutter App

```bash
cd ..
flutter run
```

### 4. Test Login

- Email: `demo@riskmonitor.com`
- Password: `demo123456`

## 🛠️ Troubleshooting

### CORS Issues

If you see CORS errors, update backend `.env`:

```env
CORS_ORIGINS=["http://localhost:8080","http://10.0.2.2:8080"]
```

For Android emulator, use `http://10.0.2.2:8000` instead of `localhost`.

### Connection Refused

For iOS Simulator, use your computer's local IP instead of localhost:

```dart
static const String baseUrl = 'http://192.168.1.100:8000/api/v1';
```

### Token Expiration

Access tokens expire after 30 minutes. Implement token refresh interceptor as shown above.

## 📱 Platform-Specific Notes

### Android

Add to `android/app/src/main/AndroidManifest.xml`:
```xml
<uses-permission android:name="android.permission.INTERNET" />
```

### iOS

Add to `ios/Runner/Info.plist`:
```xml
<key>NSAppTransportSecurity</key>
<dict>
    <key>NSAllowsArbitraryLoads</key>
    <true/>
</dict>
```

## 🔗 Useful Links

- API Documentation: http://localhost:8000/api/v1/docs
- Backend README: [README.md](README.md)
- API Guide: [API_GUIDE.md](API_GUIDE.md)
