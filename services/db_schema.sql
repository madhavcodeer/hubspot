-- Full Extraction Table for HubSpot Deals
CREATE TABLE IF NOT EXISTS hubspot_deals (
    deal_id VARCHAR(255) PRIMARY KEY,
    deal_name VARCHAR(512),
    amount DECIMAL(18, 2),
    deal_stage VARCHAR(100),
    pipeline VARCHAR(100),
    close_date TIMESTAMPTZ,
    create_date TIMESTAMPTZ,
    hs_lastmodifieddate TIMESTAMPTZ,
    hubspot_owner_id VARCHAR(100),
    
    -- ETL Metadata
    _extracted_at TIMESTAMPTZ DEFAULT NOW(),
    _scan_id VARCHAR(100),
    _tenant_id VARCHAR(100) NOT NULL
);

-- Indexes for performance
CREATE INDEX IF NOT EXISTS idx_hubspot_deals_tenant ON hubspot_deals(_tenant_id);
CREATE INDEX IF NOT EXISTS idx_hubspot_deals_stage ON hubspot_deals(deal_stage);
CREATE INDEX IF NOT EXISTS idx_hubspot_deals_dates ON hubspot_deals(create_date, close_date);
