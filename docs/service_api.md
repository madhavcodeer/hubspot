# Service API

The service exposes a RESTful API on port `5200` (Dev), `5201` (Stage), or `5202` (Prod).

## Endpoints

### `GET /health`
Returns the health status of the service.
**Response:**
```json
{
  "status": "healthy",
  "service": "hubspot_deals_etl"
}
```

### `POST /run`
Triggers the ETL pipeline execution asynchronously.
**Response:**
```json
{
  "status": "started",
  "message": "Pipeline execution triggered"
}
```

### `GET /docs`
Returns the documentation summary.
