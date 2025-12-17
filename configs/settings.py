import os
from pydantic import BaseSettings

class Settings(BaseSettings):
    # Service
    ENV: str = "dev"
    LOG_LEVEL: str = "INFO"
    
    # HubSpot
    HUBSPOT_ACCESS_TOKEN: str
    HUBSPOT_BASE_URL: str = "https://api.hubapi.com"
    HUBSPOT_MAX_RETRIES: int = 3
    HUBSPOT_TIMEOUT: int = 30
    
    # Database (Target)
    POSTGRES_DB_NAME: str = "hubspot_data"
    POSTGRES_USER: str = "postgres"
    POSTGRES_PASSWORD: str = "password"
    POSTGRES_HOST: str = "localhost"
    POSTGRES_PORT: int = 5432
    
    # Pipeline
    PIPELINE_NAME: str = "hubspot_deals_pipeline"
    TENANT_ID: str = "default_tenant"

    class Config:
        env_file = ".env"

settings = Settings()
