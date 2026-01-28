# Risk Monitor - Firebase Configuration

## Setup Instructions

### 1. Create Firebase Project

1. Go to [Firebase Console](https://console.firebase.google.com/)
2. Click "Add project"
3. Enter project name: "Risk Monitor"
4. Follow the setup wizard

### 2. Android Setup

1. In Firebase Console, go to Project Settings
2. Add Android app with package name: `com.example.risk_monitor`
3. Download `google-services.json`
4. Place it in `android/app/` directory

### 3. iOS Setup

1. In Firebase Console, go to Project Settings
2. Add iOS app with bundle ID: `com.example.riskMonitor`
3. Download `GoogleService-Info.plist`
4. Place it in `ios/Runner/` directory
5. Enable Push Notifications in Apple Developer Portal

### 4. Enable Firebase Services

In Firebase Console, enable the following services:
- Authentication (Email/Password)
- Cloud Firestore (for data storage)
- Cloud Messaging (for push notifications)

### 5. Update Configuration Files

#### API Configuration
Update `lib/core/constants/app_constants.dart` with your backend API URL.

#### Cloud Messaging Setup
The app is already configured to handle FCM messages in `lib/main.dart`.

### 6. Testing

To test push notifications:
1. Get your device token from console output (printed on app start)
2. Use Firebase Console > Cloud Messaging > Send test message
3. Enter the token and send

## Firebase Console Dashboard

### Collections Structure (if using Firestore)

```
users/
  {userId}
    - email
    - first_name
    - last_name
    - created_at
    - subscription_expiry
    - is_active

establishments/
  {establishmentId}
    - name
    - address
    - phone
    - description
    - licenses (array)
    - user_id
    - created_at
    - updated_at

alerts/
  {alertId}
    - establishment_id
    - type (regulatory/financial/supply/reputation/license)
    - title
    - description
    - status (active/completed/closed)
    - priority (high/medium/low)
    - created_at
    - due_date
    - is_read

actions/
  {actionId}
    - alert_id
    - title
    - description
    - status (pending/in_progress/completed)
    - priority (high/medium/low)
    - deadline
    - completed_at

comments/
  {commentId}
    - alert_id
    - user_id
    - user_name
    - content
    - created_at

subscriptions/
  {subscriptionId}
    - user_id
    - plan (monthly/yearly)
    - status
    - start_date
    - end_date
    - price
    - currency

payments/
  {paymentId}
    - subscription_id
    - amount
    - currency
    - status
    - payment_date
    - payment_method
```

## Security Rules Example (Firestore)

```
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    
    // Users can only read/write their own data
    match /users/{userId} {
      allow read, write: if request.auth != null && request.auth.uid == userId;
    }
    
    // Establishments belong to their owner
    match /establishments/{establishmentId} {
      allow read, write: if request.auth != null 
        && request.auth.uid == resource.data.user_id;
    }
    
    // Alerts are tied to establishments
    match /alerts/{alertId} {
      allow read: if request.auth != null;
      allow write: if request.auth != null 
        && request.auth.uid == get(/databases/$(database)/documents/establishments/$(resource.data.establishment_id)).data.user_id;
    }
    
    // Other collections follow similar patterns
  }
}
```

## Troubleshooting

### Push Notifications Not Working (iOS)
- Make sure APNs certificates are configured
- Check that `GoogleService-Info.plist` is added to Xcode project
- Ensure capabilities are added in Xcode (Push Notifications, Background Modes)

### Push Notifications Not Working (Android)
- Verify `google-services.json` is in the correct location
- Check that dependencies are correctly added to `build.gradle`
- Ensure app has INTERNET permission

### Build Issues
- Run `flutter clean`
- Run `flutter pub get`
- For iOS: Run `cd ios && pod install && cd ..`
