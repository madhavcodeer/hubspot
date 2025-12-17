import requests
import time
import logging
from typing import Dict, Any, Optional, Generator
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from configs.settings import settings

logger = logging.getLogger(__name__)

class HubSpotClientException(Exception):
    pass

class HubSpotRateLimitException(HubSpotClientException):
    pass

class HubSpotClient:
    def __init__(self):
        self.base_url = settings.HUBSPOT_BASE_URL
        self.headers = {
            "Authorization": f"Bearer {settings.HUBSPOT_ACCESS_TOKEN}",
            "Content-Type": "application/json"
        }
        self.max_retries = settings.HUBSPOT_MAX_RETRIES
        self.timeout = settings.HUBSPOT_TIMEOUT

    @retry(
        stop=stop_after_attempt(5),
        wait=wait_exponential(multiplier=1, min=2, max=10),
        retry=retry_if_exception_type((requests.exceptions.RequestException, HubSpotRateLimitException))
    )
    def _make_request(self, method: str, endpoint: str, params: Optional[Dict] = None) -> Dict[str, Any]:
        url = f"{self.base_url}{endpoint}"
        try:
            response = requests.request(
                method, 
                url, 
                headers=self.headers, 
                params=params, 
                timeout=self.timeout
            )
            
            # Handle Rate Limits (429)
            if response.status_code == 429:
                logger.warning("HubSpot rate limit reached. Retrying...")
                raise HubSpotRateLimitException("Rate limit reached")
                
            response.raise_for_status()
            return response.json()
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Request failed: {e}")
            raise HubSpotClientException(f"API request failed: {str(e)}")

    def validate_connection(self) -> bool:
        """Simple check to verify credentials"""
        try:
            # We can check account details or just try to list 1 deal
            self._make_request("GET", "/crm/v3/objects/deals", params={"limit": 1})
            return True
        except Exception as e:
            logger.error(f"Connection validation failed: {e}")
            return False

    def get_deals(self, properties: list[str], limit: int = 100, archived: bool = False, after: str = None) -> Dict[str, Any]:
        """
        Fetch deals with pagination.
        """
        params = {
            "limit": limit,
            "archived": str(archived).lower(),
            "properties": ",".join(properties)
        }
        if after:
            params["after"] = after
            
        return self._make_request("GET", "/crm/v3/objects/deals", params=params)

    def fetch_all_deals(self, properties: list[str]) -> Generator[Dict[str, Any], None, None]:
        """
        Generator to fetch all deals handling pagination automatically.
        Enforces rate limiting constraints implicitly via synchronous calls + retry logic.
        To be strictly 150/10s compliant, we might need a token bucket, but mostly the API response time + sequential processing keeps us safe.
        """
        after = None
        while True:
            response = self.get_deals(properties=properties, limit=100, after=after)
            results = response.get("results", [])
            
            for deal in results:
                yield deal
                
            paging = response.get("paging", {})
            next_page = paging.get("next", {})
            after = next_page.get("after")
            
            if not after:
                break
