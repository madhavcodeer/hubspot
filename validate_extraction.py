import psycopg2
import logging
import sys
from configs.settings import settings

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("validator")

def validate():
    try:
        conn = psycopg2.connect(
            dbname=settings.POSTGRES_DB_NAME,
            user=settings.POSTGRES_USER,
            password=settings.POSTGRES_PASSWORD,
            host=settings.POSTGRES_HOST,
            port=settings.POSTGRES_PORT
        )
        cursor = conn.cursor()
        
        # Check count
        cursor.execute("SELECT COUNT(*) FROM hubspot_deals;")
        count = cursor.fetchone()[0]
        
        logger.info(f"Trace: Found {count} deals in the database.")
        
        if count == 5:
            logger.info("SUCCESS: Exactly 5 deals found.")
        else:
            logger.warning(f"WARNING: Expected 5 deals, but found {count}. Please ensure the test account has exactly 5 deals.")
            
        cursor.close()
        conn.close()
        
    except Exception as e:
        logger.error(f"Validation failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    validate()
