# HubSpot API Integration

## Endpoint
`GET /crm/v3/objects/deals`

## Parameters
- `limit`: Number of records to return (default 100).
- `after`: Cursor for pagination.
- `properties`: Comma-separated list of properties to retrieve.
- `archived`: Whether to return archived deals (false).

## Rate Limits
HubSpot imposes a limit of **150 requests per 10 seconds** for the Professional/Enterprise tier. 

## Error Handling
- **429 Too Many Requests**: The client explicitly catches this and waits using exponential backoff.
- **5xx Server Errors**: Retries up to 3 times.
- **401 Unauthorized**: Fails immediately (log check required).
