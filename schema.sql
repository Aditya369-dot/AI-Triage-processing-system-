
-- Outage Triage MVP schema (PostgreSQL)
CREATE TABLE IF NOT EXISTS outage_tickets (
  ticket_id BIGINT PRIMARY KEY,
  timestamp TIMESTAMP NOT NULL,
  lat NUMERIC(10,6),
  lon NUMERIC(10,6),
  division TEXT,
  customer_count INT,
  description TEXT,
  device_type TEXT,
  duration_minutes INT,
  crew_notes TEXT,
  known_cause TEXT, -- label for training/evaluation
  status TEXT
);

CREATE TABLE IF NOT EXISTS crew_assignments (
  id BIGSERIAL PRIMARY KEY,
  ticket_id BIGINT REFERENCES outage_tickets(ticket_id),
  assigned_team TEXT,         -- Vegetation, Line, Substation, Contractor
  dispatch_time TIMESTAMP,
  closeout_time TIMESTAMP
);

CREATE TABLE IF NOT EXISTS model_inferences (
  id BIGSERIAL PRIMARY KEY,
  ticket_id BIGINT REFERENCES outage_tickets(ticket_id),
  predicted_cause TEXT,
  predicted_confidence NUMERIC(5,4),
  recommended_team TEXT,
  created_at TIMESTAMP DEFAULT NOW(),
  model_version TEXT
);
