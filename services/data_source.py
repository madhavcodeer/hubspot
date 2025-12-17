import dlt
from datetime import datetime
from typing import Iterator, Any, Dict
from services.hubspot_client import HubSpotClient
from configs.settings import settings

DEAL_PROPERTIES = [
    "dealname",
    "amount",
    "dealstage",
    "pipeline",
    "closedate",
    "createdate",
    "hs_lastmodifieddate",
    "hubspot_owner_id"
]

@dlt.source
def hubspot_source():
    """
    DLT Source for HubSpot Data
    """
    return hubspot_deals

@dlt.resource(
    name="hubspot_deals",
    write_disposition="merge",
    primary_key="deal_id",
    table_name="hubspot_deals"  # explicitly targeting the table we designed
)
def hubspot_deals() -> Iterator[Dict[str, Any]]:
    """
    DLT Resource that yields deals from HubSpot.
    normalization is applied here before yielding.
    """
    client = HubSpotClient()
    
    # We can add a scan_id for this run
    scan_id = datetime.utcnow().strftime("%Y%m%d%H%M%S")
    tenant_id = settings.TENANT_ID

    for deal in client.fetch_all_deals(properties=DEAL_PROPERTIES):
        properties = deal.get("properties", {})
        
        # Normalize Data
        yield {
            "deal_id": deal.get("id"),
            "deal_name": properties.get("dealname"),
            "amount": _parse_float(properties.get("amount")),
            "deal_stage": properties.get("dealstage"),
            "pipeline": properties.get("pipeline"),
            "close_date": properties.get("closedate"), # DLT handles ISO strings usually, but Hubspot sends timestamps sometimes? API v3 usually sends parsing friendly strings or UTC timestamps
            "create_date": properties.get("createdate"),
            "hs_lastmodifieddate": properties.get("hs_lastmodifieddate"),
            "hubspot_owner_id": properties.get("hubspot_owner_id"),
            
            # Metadata
            "_scan_id": scan_id,
            "_tenant_id": tenant_id,
            "_extracted_at": datetime.utcnow()
        }

def _parse_float(value: Any) -> float:
    if value is None or value == "":
        return 0.0
    try:
        return float(value)
    except ValueError:
        return 0.0
