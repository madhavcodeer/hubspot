import dlt
import logging
from configs.settings import settings
from services.data_source import hubspot_source

logging.basicConfig(level=getattr(logging, settings.LOG_LEVEL))
logger = logging.getLogger(__name__)

def run_pipeline():
    """
    Main entry point to run the HubSpot Deals ETL Pipeline.
    """
    logger.info(f"Starting pipeline: {settings.PIPELINE_NAME} for tenant: {settings.TENANT_ID}")
    
    # Configure the pipeline
    # We use the postgres destination. 
    # DLT will look for DESTINATION__POSTGRES__CREDENTIALS in env or secrets.toml
    # Or we can construct the connection string explicitly.
    
    dsn = f"postgresql://{settings.POSTGRES_USER}:{settings.POSTGRES_PASSWORD}@{settings.POSTGRES_HOST}:{settings.POSTGRES_PORT}/{settings.POSTGRES_DB_NAME}"
    
    pipeline = dlt.pipeline(
        pipeline_name=settings.PIPELINE_NAME,
        destination="postgres",
        dataset_name="public", # schema name in postgres
        credentials=dsn
    )

    # Run the pipeline
    load_info = pipeline.run(hubspot_source())
    
    logger.info(load_info)
    logger.info("Pipeline finished successfully.")

if __name__ == "__main__":
    run_pipeline()
