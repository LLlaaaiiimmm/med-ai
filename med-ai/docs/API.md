# Risk Monitor API Documentation

## Overview

The Risk Monitor API provides RESTful endpoints for the mobile application, handling authentication, user management, establishments, alerts, and subscriptions.

**Base URL**: `https://api.riskmonitor.com/api/v1`

## Authentication

### Overview
All endpoints (except authentication endpoints) require a valid JWT access token in the Authorization header:

```
Authorization: Bearer <access_token>
```

### Token Types
- **Access Token**: Short-lived (30 minutes), used for API requests
- **Refresh Token**: Long-lived (24 hours), used to obtain new access tokens

## Endpoints

### Authentication

#### Login
```http
POST /api/v1/auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "password123"
}

Response: 200 OK
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user": {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "email": "user@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "created_at": "2024-01-01T00:00:00Z",
    "subscription_expiry": "2024-12-31T00:00:00Z",
    "is_active": true
  }
}
```

#### Register
```http
POST /api/v1/auth/register
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "SecurePass123!",
  "first_name": "John",
  "last_name": "Doe"
}

Response: 201 Created
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "email": "user@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "created_at": "2024-01-01T00:00:00Z",
    "subscription_expiry": null,
    "is_active": true
  }
}
```

#### Refresh Token
```http
POST /api/v1/auth/refresh
Content-Type: application/json

{
  "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}

Response: 200 OK
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

#### Forgot Password
```http
POST /api/v1/auth/forgot-password
Content-Type: application/json

{
  "email": "user@example.com"
}

Response: 200 OK
{
  "message": "Password reset email sent successfully"
}
```

#### Reset Password
```http
POST /api/v1/auth/reset-password
Content-Type: application/json

{
  "token": "reset_token_from_email",
  "password": "NewSecurePass123!"
}

Response: 200 OK
{
  "message": "Password reset successful"
}
```

### Establishments

#### Get All Establishments
```http
GET /api/v1/establishments
Authorization: Bearer <access_token>

Response: 200 OK
[
  {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "user_id": "550e8400-e29b-41d4-a716-446655440000",
    "name": "Downtown Lounge",
    "address": "123 Main St, City, State 12345",
    "phone": "+1234567890",
    "description": "Premium lounge bar with hookah service",
    "licenses": ["Alcohol License #123", "Tobacco License #456"],
    "created_at": "2024-01-01T00:00:00Z",
    "updated_at": "2024-01-15T00:00:00Z",
    "active_alerts_count": 3,
    "pending_actions_count": 5
  }
]
```

#### Get Establishment Details
```http
GET /api/v1/establishments/{establishment_id}
Authorization: Bearer <access_token>

Response: 200 OK
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "user_id": "550e8400-e29b-41d4-a716-446655440000",
  "name": "Downtown Lounge",
  "address": "123 Main St, City, State 12345",
  "phone": "+1234567890",
  "description": "Premium lounge bar with hookah service",
  "licenses": ["Alcohol License #123", "Tobacco License #456"],
  "created_at": "2024-01-01T00:00:00Z",
  "updated_at": "2024-01-15T00:00:00Z"
}
```

#### Create Establishment
```http
POST /api/v1/establishments
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "name": "New Lounge",
  "address": "456 Oak Ave, City, State 12345",
  "phone": "+9876543210",
  "description": "New establishment opening soon",
  "licenses": ["License #789"]
}

Response: 201 Created
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "user_id": "550e8400-e29b-41d4-a716-446655440000",
  "name": "New Lounge",
  "address": "456 Oak Ave, City, State 12345",
  "phone": "+9876543210",
  "description": "New establishment opening soon",
  "licenses": ["License #789"],
  "created_at": "2024-01-20T00:00:00Z",
  "updated_at": "2024-01-20T00:00:00Z"
}
```

#### Update Establishment
```http
PUT /api/v1/establishments/{establishment_id}
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "name": "Updated Lounge Name",
  "address": "789 Pine St, City, State 12345"
}

Response: 200 OK
{ "Updated establishment object" }
```

#### Delete Establishment
```http
DELETE /api/v1/establishments/{establishment_id}
Authorization: Bearer <access_token>

Response: 200 OK
{
  "message": "Establishment deleted successfully"
}
```

### Alerts

#### Get Alerts for Establishment
```http
GET /api/v1/alerts/{establishment_id}?status=active&type=regulatory
Authorization: Bearer <access_token>

Response: 200 OK
[
  {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "establishment_id": "550e8400-e29b-41d4-a716-446655440000",
    "type": "regulatory",
    "title": "Liquor License Expiring Soon",
    "description": "Your liquor license expires in 30 days. Please initiate renewal process.",
    "status": "active",
    "priority": "high",
    "is_read": false,
    "created_at": "2024-01-01T00:00:00Z",
    "due_date": "2024-02-01T00:00:00Z",
    "updated_at": "2024-01-15T00:00:00Z"
  }
]
```

Valid parameters:
- `status`: active, completed, closed
- `type`: regulatory, financial, supply, reputation, license
- `priority`: high, medium, low

#### Get Alert Details
```http
GET /api/v1/alerts/details/{alert_id}
Authorization: Bearer <access_token>

Response: 200 OK
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "establishment_id": "550e8400-e29b-41d4-a716-446655440000",
  "type": "regulatory",
  "title": "Liquor License Expiring Soon",
  "description": "Your liquor license expires in 30 days. Please initiate renewal process.",
  "status": "active",
  "priority": "high",
  "is_read": false,
  "created_at": "2024-01-01T00:00:00Z",
  "due_date": "2024-02-01T00:00:00Z",
  "updated_at": "2024-01-15T00:00:00Z",
  "actions": [
    {
      "id": "550e8400-e29b-41d4-a716-446655440000",
      "alert_id": "550e8400-e29b-41d4-a716-446655440000",
      "title": "Submit License Renewal Application",
      "description": "Gather required documents and submit renewal application",
      "status": "pending",
      "priority": "high",
      "deadline": "2024-01-15T00:00:00Z",
      "completed_at": null,
      "created_at": "2024-01-01T00:00:00Z",
      "updated_at": "2024-01-01T00:00:00Z"
    }
  ],
  "comments": [
    {
      "id": "550e8400-e29b-41d4-a716-446655440000",
      "alert_id": "550e8400-e29b-41d4-a716-446655440000",
      "user_id": "550e8400-e29b-41d4-a716-446655440000",
      "user_name": "John Doe",
      "content": "Need to contact the licensing department for updated requirements",
      "created_at": "2024-01-05T00:00:00Z"
    }
  ]
}
```

#### Create Alert
```http
POST /api/v1/alerts
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "establishment_id": "550e8400-e29b-41d4-a716-446655440000",
  "type": "regulatory",
  "title": "New Health Inspection Required",
  "description": "Annual health inspection due based on schedule",
  "priority": "high",
  "due_date": "2024-03-01T00:00:00Z"
}

Response: 201 Created
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "establishment_id": "550e8400-e29b-41d4-a716-446655440000",
  "type": "regulatory",
  "title": "New Health Inspection Required",
  "description": "Annual health inspection due based on schedule",
  "status": "active",
  "priority": "high",
  "is_read": false,
  "created_at": "2024-01-20T00:00:00Z",
  "due_date": "2024-03-01T00:00:00Z",
  "updated_at": "2024-01-20T00:00:00Z"
}
```

#### Update Alert Status
```http
PUT /api/v1/alerts/{alert_id}/status
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "status": "completed"
}

Response: 200 OK
{ "Updated alert object" }
```

Valid statuses: `active`, `completed`, `closed`

#### Mark Alert as Read
```http
PUT /api/v1/alerts/{alert_id}/read
Authorization: Bearer <access_token>

Response: 200 OK
{ "Alert with is_read=true" }
```

#### Add Comment to Alert
```http
POST /api/v1/alerts/{alert_id}/comments
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "content": "Contacted licensing office, awaiting document requirements"
}

Response: 201 Created
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "alert_id": "550e8400-e29b-41d4-a716-446655440000",
  "user_id": "550e8400-e29b-41d4-a716-446655440000",
  "user_name": "John Doe",
  "content": "Contacted licensing office, awaiting document requirements",
  "created_at": "2024-01-20T00:00:00Z"
}
```

### Actions

#### Get Actions for Alert
```http
GET /api/v1/actions/{alert_id}
Authorization: Bearer <access_token>

Response: 200 OK
[
  {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "alert_id": "550e8400-e29b-41d4-a716-446655440000",
    "title": "Submit License Renewal Application",
    "description": "Gather and submit all required renewal documents",
    "status": "pending",
    "priority": "high",
    "deadline": "2024-02-15T00:00:00Z",
    "completed_at": null,
    "created_at": "2024-01-01T00:00:00Z",
    "updated_at": "2024-01-01T00:00:00Z"
  }
]
```

#### Update Action Status
```http
PUT /api/v1/actions/{action_id}/status
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "status": "completed"
}

Response: 200 OK
{ "Updated action object" }
```

Valid statuses: `pending`, `in_progress`, `completed`

## Error Responses

The API returns consistent error responses:

```json
{
  "error": {
    "code": "ERROR_CODE",
    "message": "Human readable error message",
    "details": {}
  }
}
```

### HTTP Status Codes & Error Codes

| Status | Error Code | Description | Example Message |
|--------|-----------|-------------|-----------------|
| 400 | `VALIDATION_ERROR` | Invalid request data | "Invalid email format" |
| 401 | `UNAUTHORIZED` | Missing or invalid token | "Invalid access token" |
| 403 | `FORBIDDEN` | Insufficient permissions | "Access denied to resource" |
| 404 | `NOT_FOUND` | Resource doesn't exist | "Establishment not found" |
| 409 | `CONFLICT` | Resource already exists | "Email already registered" |
| 422 | `UNPROCESSABLE_ENTITY` | Business logic error | "Subscription expired" |
| 429 | `RATE_LIMIT` | Too many requests | "Rate limit exceeded" |
| 500 | `INTERNAL_SERVER_ERROR` | Server error | "An unexpected error occurred" |

### Common Error Response Examples

**Authentication Error:**
```http
HTTP/1.1 401 Unauthorized
{
  "error": {
    "code": "UNAUTHORIZED",
    "message": "Invalid access token",
    "details": {}
  }
}
```

**Validation Error:**
```http
HTTP/1.1 400 Bad Request
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Email format is invalid",
    "details": {
      "field": "email",
      "value": "invalid-email"
    }
  }
}
```

**Not Found Error:**
```http
HTTP/1.1 404 Not Found
{
  "error": {
    "code": "NOT_FOUND",
    "message": "Establishment not found",
    "details": {
      "establishment_id": "550e8400-e29b-41d4-a716-446655440000"
    }
  }
}
```

## Rate Limiting

- 100 requests per minute per user
- Rate limit headers included in response:

```
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1640995200
```

When rate limit is exceeded:
```http
HTTP/1.1 429 Too Many Requests
{
  "error": {
    "code": "RATE_LIMIT_EXCEEDED",
    "message": "Rate limit exceeded. Retry after 60 seconds.",
    "details": {
      "retry_after": 60
    }
  }
}
```

## Webhooks

The API supports webhooks for real-time notifications. Contact support for webhook configuration.

## Changelog

### v1.0.0
- Initial API release
- Authentication endpoints
- Establishment management
- Alert system
- Action tracking
- Subscription management

## Support

For API support or to report issues:
- Email: support@riskmonitor.com
- GitHub Issues: https://github.com/your-org/med-ai/issues

---

**Last Updated**: January 2024
**API Version**: 1.0.0