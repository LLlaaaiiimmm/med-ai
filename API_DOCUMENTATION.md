# API Documentation for Risk Monitor

## Base URL
```
https://api.riskmonitor.com/api/v1
```

## Authentication

### Login
```http
POST /auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "password123"
}

Response:
{
  "access_token": "eyJhbGci...",
  "refresh_token": "eyJhbGci...",
  "user": {
    "id": "user_id",
    "email": "user@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "created_at": "2024-01-01T00:00:00Z",
    "subscription_expiry": "2024-12-31T00:00:00Z",
    "is_active": true
  }
}
```

### Register
```http
POST /auth/register
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "password123",
  "first_name": "John",
  "last_name": "Doe"
}

Response: Same as login
```

### Forgot Password
```http
POST /auth/forgot-password
Content-Type: application/json

{
  "email": "user@example.com"
}

Response:
{
  "message": "Password reset email sent"
}
```

### Reset Password
```http
POST /auth/reset-password
Content-Type: application/json

{
  "token": "reset_token",
  "password": "new_password"
}

Response:
{
  "message": "Password reset successful"
}
```

### Refresh Token
```http
POST /auth/refresh
Content-Type: application/json

{
  "refresh_token": "eyJhbGci..."
}

Response:
{
  "access_token": "eyJhbGci...",
  "refresh_token": "eyJhbGci..."
}
```

## Establishments

### Get All Establishments
```http
GET /establishments
Authorization: Bearer {access_token}

Response:
[
  {
    "id": "est_id",
    "name": "Downtown Lounge",
    "address": "123 Main St",
    "phone": "+1234567890",
    "description": "Premium lounge bar",
    "licenses": ["Alcohol License #123"],
    "created_at": "2024-01-01T00:00:00Z",
    "updated_at": "2024-01-01T00:00:00Z",
    "active_alerts_count": 3,
    "pending_actions_count": 5
  }
]
```

### Get Establishment Details
```http
GET /establishments/{id}
Authorization: Bearer {access_token}

Response: Single establishment object
```

### Create Establishment
```http
POST /establishments
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "name": "New Lounge",
  "address": "456 Oak Ave",
  "phone": "+9876543210",
  "description": "New establishment",
  "licenses": ["License #456"]
}

Response: Created establishment object
```

### Update Establishment
```http
PUT /establishments/{id}
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "name": "Updated Name",
  "address": "789 Pine St"
}

Response: Updated establishment object
```

### Delete Establishment
```http
DELETE /establishments/{id}
Authorization: Bearer {access_token}

Response:
{
  "message": "Establishment deleted"
}
```

## Alerts

### Get Alerts for Establishment
```http
GET /alerts/{establishment_id}?status=active&type=regulatory
Authorization: Bearer {access_token}

Response:
[
  {
    "id": "alert_id",
    "establishment_id": "est_id",
    "type": "regulatory",
    "title": "License Expiring Soon",
    "description": "Your alcohol license expires in 30 days",
    "status": "active",
    "priority": "high",
    "created_at": "2024-01-01T00:00:00Z",
    "due_date": "2024-02-01T00:00:00Z",
    "is_read": false
  }
]
```

### Get Alert Details
```http
GET /alerts/details/{id}
Authorization: Bearer {access_token}

Response: Alert object with actions and comments
```

### Mark Alert as Read
```http
PUT /alerts/{id}/read
Authorization: Bearer {access_token}

Response: Updated alert object
```

### Update Alert Status
```http
PUT /alerts/{id}/status
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "status": "completed"
}

Response: Updated alert object
```

### Add Comment to Alert
```http
POST /alerts/{id}/comments
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "content": "This is a comment"
}

Response:
{
  "id": "comment_id",
  "alert_id": "alert_id",
  "user_id": "user_id",
  "user_name": "John Doe",
  "content": "This is a comment",
  "created_at": "2024-01-01T00:00:00Z"
}
```

## Actions

### Get Actions for Alert
```http
GET /actions/{alert_id}
Authorization: Bearer {access_token}

Response:
[
  {
    "id": "action_id",
    "alert_id": "alert_id",
    "title": "Renew License",
    "description": "Submit renewal application",
    "status": "pending",
    "priority": "high",
    "deadline": "2024-01-15T00:00:00Z",
    "completed_at": null
  }
]
```

### Update Action Status
```http
PUT /actions/{id}/status
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "status": "completed"
}

Response: Updated action object
```

## Subscription

### Get Subscription
```http
GET /subscriptions/{user_id}
Authorization: Bearer {access_token}

Response:
{
  "id": "sub_id",
  "user_id": "user_id",
  "plan": "monthly",
  "status": "active",
  "start_date": "2024-01-01T00:00:00Z",
  "end_date": "2024-02-01T00:00:00Z",
  "price": 29.99,
  "currency": "USD",
  "payment_history": []
}
```

### Create Subscription
```http
POST /subscriptions
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "plan": "monthly",
  "payment_method": "card"
}

Response: Created subscription object
```

### Renew Subscription
```http
POST /subscriptions/{id}/renew
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "payment_method": "card"
}

Response: Updated subscription object
```

### Get Payment History
```http
GET /subscriptions/{user_id}/payments
Authorization: Bearer {access_token}

Response:
[
  {
    "id": "payment_id",
    "subscription_id": "sub_id",
    "amount": 29.99,
    "currency": "USD",
    "status": "completed",
    "payment_date": "2024-01-01T00:00:00Z",
    "payment_method": "card"
  }
]
```

## Error Responses

All endpoints may return error responses in the following format:

```json
{
  "error": {
    "code": "ERROR_CODE",
    "message": "Human readable error message",
    "details": {}
  }
}
```

### Common Error Codes
- `UNAUTHORIZED` (401): Invalid or expired token
- `FORBIDDEN` (403): Insufficient permissions
- `NOT_FOUND` (404): Resource not found
- `VALIDATION_ERROR` (400): Invalid request data
- `INTERNAL_SERVER_ERROR` (500): Server error

## Rate Limiting

- 100 requests per minute per user
- Rate limit headers included in responses:
  - `X-RateLimit-Limit`: Request limit
  - `X-RateLimit-Remaining`: Remaining requests
  - `X-RateLimit-Reset`: Unix timestamp when limit resets
