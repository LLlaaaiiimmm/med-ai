# Risk Monitor API Guide

Complete API reference for Risk Monitor backend.

## Base URL

```
http://localhost:8000/api/v1
```

## Authentication

All protected endpoints require a Bearer token in the Authorization header:

```
Authorization: Bearer <access_token>
```

### Obtaining Tokens

**Register:**
```bash
POST /auth/register
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "SecurePass123",
  "name": "John Doe",
  "phone": "+79001234567",
  "company_name": "My Lounge"
}
```

**Response:**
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

**Login:**
```bash
POST /auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "SecurePass123"
}
```

**Refresh Token:**
```bash
POST /auth/refresh
Content-Type: application/json

{
  "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

## Endpoints

### 🔐 Authentication

#### POST /auth/register
Register a new user account.

#### POST /auth/login
Authenticate and receive tokens.

#### POST /auth/refresh
Refresh access token using refresh token.

#### POST /auth/forgot-password
Request password reset email.

**Request:**
```json
{
  "email": "user@example.com"
}
```

#### POST /auth/reset-password
Reset password with token.

**Request:**
```json
{
  "token": "reset_token_from_email",
  "new_password": "NewSecurePass123"
}
```

#### POST /auth/logout
Logout (invalidate token on client side).

---

### 👤 Users

#### GET /users/me
Get current user profile.

**Response:**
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
  "last_login": "2024-01-29T08:00:00Z",
  "settings": {
    "language": "ru",
    "notifications_enabled": true,
    "theme": "dark",
    "timezone": "Europe/Moscow"
  }
}
```

#### PUT /users/me
Update current user profile.

**Request:**
```json
{
  "name": "John Smith",
  "phone": "+79009876543",
  "settings": {
    "language": "en",
    "theme": "light"
  }
}
```

#### POST /users/me/change-password
Change password.

**Request:**
```json
{
  "old_password": "OldPass123",
  "new_password": "NewPass456"
}
```

#### DELETE /users/me
Delete user account.

---

### 🏢 Establishments

#### GET /establishments
List all establishments for current user.

**Query Parameters:**
- `page` (default: 1)
- `page_size` (default: 10, max: 100)

**Response:**
```json
{
  "items": [
    {
      "id": "507f1f77bcf86cd799439011",
      "owner_id": "507f1f77bcf86cd799439012",
      "name": "Golden Lounge",
      "type": "lounge_bar",
      "address": "123 Main Street",
      "city": "Moscow",
      "region": "Moscow Region",
      "phone": "+74951234567",
      "email": "info@golden.com",
      "licenses": [
        {
          "license_type": "Alcohol Service",
          "license_number": "AL123456",
          "issued_date": "2023-01-15",
          "expiry_date": "2024-01-15",
          "status": "valid"
        }
      ],
      "employee_count": 15,
      "status": "active",
      "created_at": "2024-01-01T00:00:00Z",
      "updated_at": "2024-01-29T00:00:00Z"
    }
  ],
  "total": 1,
  "page": 1,
  "page_size": 10,
  "total_pages": 1
}
```

#### POST /establishments
Create new establishment.

**Request:**
```json
{
  "name": "Golden Lounge",
  "type": "lounge_bar",
  "address": "123 Main Street",
  "city": "Moscow",
  "region": "Moscow Region",
  "phone": "+74951234567",
  "email": "info@golden.com",
  "employee_count": 15
}
```

#### GET /establishments/{id}
Get establishment details.

#### PUT /establishments/{id}
Update establishment.

#### DELETE /establishments/{id}
Delete establishment.

---

### ⚠️ Risks

#### GET /risks
List all risk types.

**Query Parameters:**
- `category` (optional): regulatory, financial, supply, reputation, license
- `severity` (optional): critical, high, medium, low

**Response:**
```json
{
  "items": [
    {
      "id": "507f1f77bcf86cd799439011",
      "category": "regulatory",
      "name": "Smoking Ban Violation",
      "description": "Risk of violating smoking regulations",
      "severity": "critical",
      "icon": "smoking_ban",
      "color": "#DC2626",
      "mitigation_steps": "Ensure proper ventilation",
      "created_at": "2024-01-01T00:00:00Z"
    }
  ],
  "total": 1
}
```

#### GET /risks/{id}
Get risk details.

---

### 🚨 Alerts

#### GET /alerts/establishment/{establishment_id}
List alerts for establishment.

**Query Parameters:**
- `page` (default: 1)
- `page_size` (default: 10)
- `status_filter` (optional): active, completed, closed

#### POST /alerts/establishment/{establishment_id}
Create new alert.

**Request:**
```json
{
  "risk_id": "507f1f77bcf86cd799439011",
  "title": "License Expiring Soon",
  "description": "Your liquor license will expire in 30 days",
  "priority": "high",
  "due_date": "2024-02-15T00:00:00Z",
  "notes": "Need to prepare documents"
}
```

#### GET /alerts/{id}
Get alert details.

#### PUT /alerts/{id}/status
Update alert status.

**Request:**
```json
{
  "status": "completed"
}
```

#### PUT /alerts/{id}/read
Mark alert as read.

**Request:**
```json
{
  "is_read": true
}
```

#### POST /alerts/{id}/comments
Add comment to alert.

**Request:**
```json
{
  "text": "Started working on this issue"
}
```

#### GET /alerts/{id}/comments
Get alert comments.

---

### ✅ Actions

#### GET /actions/alert/{alert_id}
List actions for alert.

#### POST /actions
Create new action.

**Request:**
```json
{
  "alert_id": "507f1f77bcf86cd799439011",
  "title": "Renew License",
  "description": "Submit renewal application",
  "priority": "high",
  "deadline": "2024-02-10T00:00:00Z",
  "assigned_to": "John Doe"
}
```

#### GET /actions/{id}
Get action details.

#### PUT /actions/{id}/status
Update action status.

**Request:**
```json
{
  "status": "completed"
}
```

#### PUT /actions/{id}
Update action.

#### DELETE /actions/{id}
Delete action.

---

### 💳 Subscriptions

#### GET /subscriptions/me
Get current user subscription.

#### POST /subscriptions
Create new subscription.

**Request:**
```json
{
  "plan": "monthly",
  "currency": "USD",
  "payment_method": "card"
}
```

#### PUT /subscriptions/{id}
Update subscription.

#### POST /subscriptions/{id}/renew
Renew subscription.

#### GET /subscriptions/{user_id}/payments
Get payment history.

---

### 💰 Payments

#### POST /payments/stripe/checkout
Create Stripe checkout session.

**Request:**
```json
{
  "subscription_id": "507f1f77bcf86cd799439011",
  "success_url": "https://app.com/success",
  "cancel_url": "https://app.com/cancel"
}
```

**Response:**
```json
{
  "checkout_url": "https://checkout.stripe.com/...",
  "session_id": "cs_test_..."
}
```

#### GET /payments/{id}
Get payment details.

---

### 📊 Dashboard

#### GET /dashboard/establishment/{establishment_id}
Get dashboard summary.

**Response:**
```json
{
  "establishment_id": "507f1f77bcf86cd799439011",
  "establishment_name": "Golden Lounge",
  "active_alerts_count": 5,
  "completed_alerts_count": 12,
  "pending_actions_count": 3,
  "in_progress_actions_count": 2,
  "completed_actions_count": 8,
  "recent_alerts": [...],
  "pending_actions": [...],
  "risk_summary": [
    {
      "category": "regulatory",
      "count": 2,
      "severity_breakdown": {
        "critical": 1,
        "high": 1,
        "medium": 0,
        "low": 0
      }
    }
  ],
  "expiring_licenses_count": 1
}
```

---

## Error Responses

All errors follow this format:

```json
{
  "success": false,
  "error": {
    "code": 400,
    "message": "Error description",
    "details": [
      {
        "field": "email",
        "message": "Invalid email format",
        "type": "value_error"
      }
    ]
  }
}
```

### HTTP Status Codes

- `200` - Success
- `201` - Created
- `400` - Bad Request
- `401` - Unauthorized
- `403` - Forbidden
- `404` - Not Found
- `422` - Validation Error
- `500` - Internal Server Error

---

## Rate Limiting

API requests are limited to 60 requests per minute per IP address.

## Pagination

List endpoints support pagination:
- `page`: Page number (starts at 1)
- `page_size`: Items per page (default: 10, max: 100)

Response includes:
- `total`: Total items
- `page`: Current page
- `page_size`: Items per page
- `total_pages`: Total pages

## Filtering & Sorting

Some endpoints support filtering and sorting via query parameters. Check individual endpoint documentation.
