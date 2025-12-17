# HubSpot Deals ETL Service Documentation

## Overview
This service extracts Deals data from HubSpot CRM v3 API and loads it into a PostgreSQL database using the DLT (Data Load Tool) library pattern.

## Architecture
- **Source**: HubSpot CRM API (Deals object)
- **Extraction**: Python `dlt` library with custom Resource.
- **Loading**: PostgreSQL Database.
- **Service**: Flask-based API for orchestration and health checks.

## API Integration (`/docs/api_integration.md`)

### Authentication
Uses HubSpot Private App Access Token.
Header: `Authorization: Bearer <ACCESS_TOKEN>`

### Rate Limiting
- Respects HubSpot limit of 150 requests per 10 seconds.
- Implements exponential backoff using `tenacity`.

### Pagination
- Uses cursor-based pagination (`after` parameter).
- Batch size: 100 records per request.

## Database Schema (`/docs/db_schema.md`)

Target Table: `hubspot_deals`

| Column | Type | Description |
|--------|------|-------------|
| deal_id | VARCHAR | Primary Key (HubSpot ID) |
| deal_name | VARCHAR | Deal Name |
| amount | DECIMAL | Deal Amount |
| deal_stage | VARCHAR | Pipeline Stage ID |
| pipeline | VARCHAR | Pipeline ID |
| close_date | TIMESTAMPTZ | Expected Close Date |
| ... | ... | ... |
| _extracted_at | TIMESTAMPTZ | Metadata: Extraction Timestamp |

## Running the Service
1. **Docker**: `docker-compose up --build`
2. **Manual**: `python service.py`

## Endpoints
- `GET /health`: Health check.
- `POST /run`: Trigger extraction.
- `GET /docs`: View API documentation.
