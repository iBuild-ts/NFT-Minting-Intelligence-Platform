# NFT Minting Intelligence Platform - API Documentation

## Base URL

```
http://localhost:5000/api
```

## Authentication

Currently using JWT tokens (to be implemented). Include token in headers:

```
Authorization: Bearer <your_jwt_token>
```

## Response Format

All responses are in JSON format:

```json
{
  "success": true,
  "data": {},
  "error": null,
  "timestamp": "2025-12-12T15:00:00Z"
}
```

---

## Endpoints

### Health Check

#### GET /health

Check API health status.

**Response:**
```json
{
  "status": "healthy",
  "version": "1.0.0",
  "timestamp": "2025-12-12T15:00:00Z"
}
```

---

## Mints

### GET /mints

Get all upcoming mints with pagination.

**Query Parameters:**
- `page` (int): Page number (default: 1)
- `limit` (int): Items per page (default: 20)
- `blockchain` (string): Filter by blockchain (ethereum, solana, polygon, etc.)
- `status` (string): Filter by status (upcoming, live, completed)
- `min_hype` (float): Minimum hype score (0-100)
- `max_price` (float): Maximum mint price
- `whitelist_only` (bool): Only show whitelist mints

**Example:**
```bash
curl "http://localhost:5000/api/mints?blockchain=ethereum&min_hype=70"
```

**Response:**
```json
{
  "success": true,
  "count": 42,
  "data": [
    {
      "id": "mint-123",
      "project_name": "Pixel Apes NFT",
      "blockchain": "ethereum",
      "mint_date": "2025-12-15T10:00:00Z",
      "mint_price": 0.5,
      "mint_price_currency": "ETH",
      "supply_limit": 5000,
      "whitelist_required": true,
      "hype_score": 78,
      "risk_score": 15,
      "status": "upcoming",
      "website": "https://pixelapes.io",
      "twitter": "https://twitter.com/pixelapes",
      "discord": "https://discord.gg/pixelapes",
      "image_url": "https://...",
      "social_mentions": 2500,
      "twitter_followers": 45000,
      "discord_members": 12000
    }
  ]
}
```

### GET /mints/{id}

Get detailed information about a specific mint.

**Parameters:**
- `id` (string): Mint ID

**Example:**
```bash
curl http://localhost:5000/api/mints/mint-123
```

**Response:**
```json
{
  "success": true,
  "data": {
    "id": "mint-123",
    "project_name": "Pixel Apes NFT",
    "description": "Unique pixel art NFTs with utility in gaming ecosystem",
    "blockchain": "ethereum",
    "contract_address": "0x...",
    "mint_date": "2025-12-15T10:00:00Z",
    "mint_time": "10:00 UTC",
    "mint_price": 0.5,
    "mint_price_currency": "ETH",
    "supply_limit": 5000,
    "whitelist_required": true,
    "whitelist_spots": 1000,
    "team_name": "Pixel Studios",
    "team_verified": true,
    "website": "https://pixelapes.io",
    "twitter": "https://twitter.com/pixelapes",
    "discord": "https://discord.gg/pixelapes",
    "hype_score": 78,
    "risk_score": 15,
    "social_mentions": 2500,
    "twitter_followers": 45000,
    "discord_members": 12000,
    "floor_price": 1.2,
    "secondary_volume": 5000,
    "total_volume": 2500000,
    "image_url": "https://...",
    "source": "NFT Calendar",
    "last_updated": "2025-12-12T15:00:00Z",
    "created_at": "2025-12-10T08:00:00Z"
  }
}
```

### POST /mints/search

Advanced search with filters.

**Request Body:**
```json
{
  "search_text": "pixel",
  "blockchain": "ethereum",
  "min_price": 0.1,
  "max_price": 5.0,
  "status": "upcoming",
  "whitelist_only": false,
  "min_hype_score": 60
}
```

**Response:**
```json
{
  "success": true,
  "count": 5,
  "data": [...]
}
```

---

## Alerts

### GET /alerts

Get all user alerts.

**Query Parameters:**
- `active_only` (bool): Only return active alerts (default: true)

**Response:**
```json
{
  "success": true,
  "count": 3,
  "data": [
    {
      "id": "alert-123",
      "user_id": "user-456",
      "mint_id": "mint-789",
      "alert_type": "email",
      "is_active": true,
      "trigger_on_live": true,
      "trigger_on_price_change": false,
      "price_threshold": null,
      "last_triggered": null,
      "trigger_count": 0,
      "created_at": "2025-12-10T08:00:00Z",
      "updated_at": "2025-12-10T08:00:00Z"
    }
  ]
}
```

### POST /alerts

Create a new alert.

**Request Body:**
```json
{
  "mint_id": "mint-123",
  "alert_type": "email",
  "trigger_on_live": true,
  "trigger_on_price_change": false,
  "price_threshold": null
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "id": "alert-new-123",
    "mint_id": "mint-123",
    "alert_type": "email",
    "is_active": true,
    "created_at": "2025-12-12T15:00:00Z"
  }
}
```

### PUT /alerts/{id}

Update an alert.

**Parameters:**
- `id` (string): Alert ID

**Request Body:**
```json
{
  "is_active": false,
  "alert_type": "sms"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "id": "alert-123",
    "is_active": false,
    "alert_type": "sms",
    "updated_at": "2025-12-12T15:00:00Z"
  }
}
```

### DELETE /alerts/{id}

Delete an alert.

**Parameters:**
- `id` (string): Alert ID

**Response:**
```json
{
  "success": true,
  "message": "Alert deleted successfully"
}
```

---

## Analytics

### GET /analytics/trending

Get trending mints.

**Query Parameters:**
- `limit` (int): Number of results (default: 10)
- `days` (int): Look back period in days (default: 7)

**Response:**
```json
{
  "success": true,
  "count": 10,
  "data": [
    {
      "id": "mint-123",
      "project_name": "Pixel Apes NFT",
      "blockchain": "ethereum",
      "hype_score": 92,
      "activity_count": 245,
      "mint_date": "2025-12-15T10:00:00Z",
      "social_mentions": 5234
    }
  ]
}
```

### GET /analytics/distribution

Get blockchain distribution.

**Response:**
```json
{
  "success": true,
  "data": {
    "ethereum": 145,
    "solana": 98,
    "polygon": 67,
    "arbitrum": 34,
    "optimism": 28
  }
}
```

### GET /analytics/price-stats

Get price statistics.

**Response:**
```json
{
  "success": true,
  "data": {
    "min_price": 0.01,
    "max_price": 10.5,
    "avg_price": 0.75,
    "median_price": 0.5,
    "total_count": 372
  }
}
```

### GET /analytics/success-rate

Get success rate for completed mints.

**Query Parameters:**
- `days` (int): Look back period in days (default: 30)

**Response:**
```json
{
  "success": true,
  "data": {
    "total_mints": 45,
    "successful_mints": 35,
    "success_rate": 77.78,
    "period_days": 30
  }
}
```

### GET /analytics/hype-distribution

Get hype score distribution.

**Response:**
```json
{
  "success": true,
  "data": {
    "0-20": 45,
    "20-40": 89,
    "40-60": 156,
    "60-80": 234,
    "80-100": 145
  }
}
```

### GET /analytics/upcoming-by-date

Get upcoming mints grouped by date.

**Query Parameters:**
- `days` (int): Number of days to look ahead (default: 30)

**Response:**
```json
{
  "success": true,
  "data": [
    {
      "date": "2025-12-13",
      "mints": [
        {
          "id": "mint-123",
          "project_name": "Polygon Punks",
          "blockchain": "polygon",
          "mint_price": 25,
          "hype_score": 62
        }
      ]
    }
  ]
}
```

---

## Users

### POST /auth/register

Register a new user.

**Request Body:**
```json
{
  "username": "newuser",
  "email": "user@example.com",
  "password": "secure_password",
  "full_name": "New User"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "id": "user-123",
    "username": "newuser",
    "email": "user@example.com",
    "created_at": "2025-12-12T15:00:00Z"
  }
}
```

### POST /auth/login

Login user.

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "secure_password"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "token": "eyJhbGciOiJIUzI1NiIs...",
    "user": {
      "id": "user-123",
      "username": "newuser",
      "email": "user@example.com"
    }
  }
}
```

### GET /users/{id}

Get user profile.

**Parameters:**
- `id` (string): User ID

**Response:**
```json
{
  "success": true,
  "data": {
    "id": "user-123",
    "username": "newuser",
    "email": "user@example.com",
    "full_name": "New User",
    "preferred_blockchains": ["ethereum", "solana"],
    "price_range_min": 0.1,
    "price_range_max": 5.0,
    "preferred_themes": ["art", "gaming"],
    "email_notifications": true,
    "sms_notifications": false,
    "wallet_address": "0x...",
    "created_at": "2025-12-12T15:00:00Z"
  }
}
```

### PUT /users/{id}/preferences

Update user preferences.

**Parameters:**
- `id` (string): User ID

**Request Body:**
```json
{
  "preferred_blockchains": ["ethereum", "solana", "polygon"],
  "price_range_min": 0.05,
  "price_range_max": 10.0,
  "preferred_themes": ["art", "gaming", "music"],
  "email_notifications": true,
  "sms_notifications": true,
  "phone_number": "+1234567890"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "id": "user-123",
    "preferred_blockchains": ["ethereum", "solana", "polygon"],
    "updated_at": "2025-12-12T15:00:00Z"
  }
}
```

---

## Error Responses

### 400 Bad Request
```json
{
  "success": false,
  "error": "Invalid request parameters",
  "details": "Missing required field: blockchain"
}
```

### 401 Unauthorized
```json
{
  "success": false,
  "error": "Unauthorized",
  "message": "Invalid or missing authentication token"
}
```

### 404 Not Found
```json
{
  "success": false,
  "error": "Not found",
  "message": "Mint with ID 'mint-123' not found"
}
```

### 500 Internal Server Error
```json
{
  "success": false,
  "error": "Internal server error",
  "message": "An unexpected error occurred"
}
```

---

## Rate Limiting

API requests are rate limited to:
- **100 requests per hour** for authenticated users
- **10 requests per hour** for unauthenticated users

Rate limit headers:
```
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1702400000
```

---

## Pagination

List endpoints support pagination:

**Query Parameters:**
- `page` (int): Page number (default: 1)
- `limit` (int): Items per page (default: 20, max: 100)

**Response:**
```json
{
  "success": true,
  "data": [...],
  "pagination": {
    "page": 1,
    "limit": 20,
    "total": 372,
    "pages": 19
  }
}
```

---

## Webhooks

Subscribe to events via webhooks:

```bash
POST /webhooks/subscribe
{
  "url": "https://your-domain.com/webhook",
  "events": ["mint.created", "mint.updated", "alert.triggered"]
}
```

---

## Testing

Use curl or Postman to test endpoints:

```bash
# Get mints
curl -X GET http://localhost:5000/api/mints

# Create alert
curl -X POST http://localhost:5000/api/alerts \
  -H "Content-Type: application/json" \
  -d '{"mint_id":"mint-123","alert_type":"email"}'

# Search mints
curl -X POST http://localhost:5000/api/mints/search \
  -H "Content-Type: application/json" \
  -d '{"blockchain":"ethereum","min_hype":70}'
```

---

## Support

For API issues or questions:
- Check logs: `tail -f logs/nft_platform.log`
- Review this documentation
- Open GitHub issue
- Contact: support@nftintelligence.io

---

**Last Updated**: December 2025
