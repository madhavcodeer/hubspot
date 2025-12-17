# HubSpot Deals ETL Service

A production-ready, enterprise-grade ETL service designed to extract Deals data from the HubSpot CRM API v3 and load it into a PostgreSQL database. This service handles rate limiting, cursor-based pagination, and schema normalization, built using the [DLT (Data Load Tool)](https://dlthub.com/) architecture.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-green)
![Docker](https://img.shields.io/badge/Docker-Enabled-blue)
![Status](https://img.shields.io/badge/Status-Production%20Ready-success)

## 🚀 Features

-   **Robust Extraction**: Implements HubSpot API v3 with cursor-based pagination (`after`) and automatic retry logic for rate limits (429 handling).
-   **Data Normalization**: Automatically maps HubSpot properties (`dealname`, `amount`, `dealstage`) to a strongly-typed PostgreSQL schema.
-   **Enterprise Architecture**:
    -   **Multi-tenant ready** with `_tenant_id` isolation.
    -   **Audit trails** with `_extracted_at` and `_scan_id`.
    -   **Performance optimized** with SQL indexes on high-cardinality columns.
-   **Microservice Design**: Exposed via a Flask API for orchestration and health monitoring.
-   **Containerized**: Full Docker and Docker Compose support for immediate deployment.

## 🛠️ Tech Stack

-   **Language**: Python 3.9+
-   **ETL Framework**: `dlt` (Source/Resource pattern)
-   **Database**: PostgreSQL
-   **API**: Flask
-   **Resilience**: `tenacity` for retries and backoff
-   **Configuration**: `pydantic` for environment validation

## 📂 Project Structure

```
hubspot-deals-etl/
├── configs/            # Configuration and Settings
├── docs/               # Detailed Documentation
├── services/           # Core Logic
│   ├── data_source.py  # DLT Resource Definition
│   ├── hubspot_client.py # API Client with Rate Limiting
│   └── db_schema.sql   # Database Schema
├── Dockerfile          # Container Definition
├── docker-compose.yml  # Local Development Stack
├── main.py             # Pipeline Entry Point
├── service.py          # Flask API Service
└── requirements.txt    # Dependencies
```

## ⚡ Getting Started

### Prerequisites

-   Docker & Docker Compose
-   HubSpot Private App Access Token

### 1. Configuration

Copy the example environment file:

```bash
cp .env.example .env
```

Edit `.env` and add your HubSpot Access Token:

```ini
HUBSPOT_ACCESS_TOKEN=your_private_app_token
```

### 2. Run with Docker

Build and start the services (Application + PostgreSQL):

```bash
docker-compose up --build
```

The service will be available at imports `http://localhost:5200`.

### 3. Trigger Extraction

You can trigger the pipeline manually via the API:

```bash
curl -X POST http://localhost:5200/run
```

Check health status:

```bash
curl http://localhost:5200/health
```

### 4. Direct Execution (Python)

If you prefer running without Docker:

```bash
pip install -r requirements.txt
python main.py
```

## 📖 Documentation

Detailed documentation is available in the `docs/` directory:

-   [API Integration Details](docs/api_integration.md)
-   [Database Schema](docs/db_schema.md)
-   [Service API](docs/service_api.md)

## 🧪 Validation

To verify the extraction logic against a test dataset (e.g., ensuring exactly 5 deals are present):

```bash
python validate_extraction.py
```

## 📝 License

This project is open-source and available under the simple MIT License.
