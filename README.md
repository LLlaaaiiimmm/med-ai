# Risk Monitor

A comprehensive mobile application for lounge bar and hookah lounge owners to track key risks and receive alerts to prevent issues.

## Features

### Authentication
- User registration and login
- Password recovery
- JWT token authentication with refresh token support
- Secure token storage

### Dashboard
- Overview of all establishments
- Summary of active alerts and pending actions
- Quick access to establishment details

### Establishments Management
- Add, edit, and delete establishments
- Track licenses and other documentation
- View active risks and pending actions per establishment

### Alerts & Risks
- Real-time alerts for various risk categories:
  - Regulatory risks
  - Financial risks
  - Supply chain issues
  - Reputation risks
  - License issues
- Alert filtering and sorting
- Detailed alert information with recommended actions

### Actions
- Track recommended actions to mitigate risks
- Mark actions as completed
- View action history and deadlines
- Priority-based action management

### Subscription Management
- Monthly and yearly subscription plans
- Payment method integration (Card, Apple Pay, Google Pay)
- Payment history tracking
- Subscription renewal

### Settings
- Language selection (Russian/English)
- Dark/Light/System theme
- Push notification management
- Profile management

## Tech Stack

- **Framework**: Flutter (Dart)
- **State Management**: GetX
- **HTTP Client**: Dio
- **Storage**: Flutter Secure Storage, SharedPreferences
- **Push Notifications**: Firebase Cloud Messaging
- **Localization**: flutter_localizations

## Project Structure

```
lib/
├── config/
│   └── routes.dart                 # App routes configuration
├── core/
│   ├── constants/
│   │   ├── app_constants.dart      # App-wide constants
│   │   └── app_colors.dart         # Color definitions
│   ├── theme/
│   │   └── app_theme.dart          # Light and dark themes
│   └── utils/                      # Utility functions
├── data/
│   ├── models/                      # Data models
│   │   ├── user.dart
│   │   ├── establishment.dart
│   │   ├── alert.dart
│   │   └── subscription.dart
│   ├── repositories/               # Data repositories
│   │   ├── auth_repository.dart
│   │   ├── establishment_repository.dart
│   │   ├── alert_repository.dart
│   │   └── subscription_repository.dart
│   └── services/                    # External services
│       ├── api_service.dart
│       └── storage_service.dart
├── presentation/
│   ├── controllers/                # GetX controllers
│   │   ├── auth_controller.dart
│   │   ├── establishment_controller.dart
│   │   ├── alert_controller.dart
│   │   ├── subscription_controller.dart
│   │   └── settings_controller.dart
│   ├── screens/                     # UI screens
│   │   ├── auth/
│   │   ├── dashboard/
│   │   ├── establishment/
│   │   ├── alerts/
│   │   ├── profile/
│   │   └── subscription/
│   └── widgets/                     # Reusable widgets
├── l10n/
│   └── app_localizations.dart      # Localization strings
└── main.dart                        # App entry point
```

## Getting Started

### Prerequisites

- Flutter SDK (>=3.0.0)
- Dart SDK
- Android Studio / Xcode
- Firebase project setup

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd risk_monitor
```

2. Install dependencies:
```bash
flutter pub get
```

3. Set up Firebase:
   - Create a Firebase project at console.firebase.google.com
   - Add Android and iOS apps
   - Download `google-services.json` for Android and place it in `android/app/`
   - Download `GoogleService-Info.plist` for iOS and place it in `ios/Runner/`

4. Run the app:
```bash
flutter run
```

### API Configuration

Update the API base URL in `lib/core/constants/app_constants.dart`:

```dart
static const String apiBaseUrl = 'https://your-api-domain.com/api/v1';
```

### Build

**Debug Build:**
```bash
flutter run --debug
```

**Release Build (Android):**
```bash
flutter build apk --release
flutter build appbundle --release
```

**Release Build (iOS):**
```bash
flutter build ios --release
```

## Testing

Run unit tests:
```bash
flutter test test/unit/
```

Run widget tests:
```bash
flutter test test/widget/
```

Run integration tests:
```bash
flutter test integration_test/
```

Run all tests:
```bash
flutter test
```

## API Endpoints

### Authentication
- `POST /auth/login` - User login
- `POST /auth/register` - User registration
- `POST /auth/forgot-password` - Request password reset
- `POST /auth/reset-password` - Reset password
- `POST /auth/logout` - User logout

### Establishments
- `GET /establishments` - Get all establishments
- `GET /establishments/:id` - Get establishment details
- `POST /establishments` - Create establishment
- `PUT /establishments/:id` - Update establishment
- `DELETE /establishments/:id` - Delete establishment

### Alerts
- `GET /alerts/:establishment_id` - Get alerts for establishment
- `GET /alerts/details/:id` - Get alert details
- `PUT /alerts/:id/read` - Mark alert as read
- `PUT /alerts/:id/status` - Update alert status
- `POST /alerts/:id/comments` - Add comment to alert

### Actions
- `GET /actions/:alert_id` - Get actions for alert
- `PUT /actions/:id/status` - Update action status

### Subscription
- `GET /subscriptions/:user_id` - Get subscription info
- `POST /subscriptions` - Create subscription
- `POST /subscriptions/:id/renew` - Renew subscription
- `GET /subscriptions/:user_id/payments` - Get payment history

## Localization

The app supports Russian (primary) and English languages. To add a new language:

1. Add translation strings to `lib/l10n/app_localizations.dart`
2. Update the `supportedLocales` list in `lib/main.dart`

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is proprietary software. All rights reserved.

## Support

For support, email support@riskmonitor.com or contact through the app's support section.
