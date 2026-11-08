-- ii-enquiries — durable store for the Impossible Interiors enquiry form.
-- Applied at enablement: wrangler d1 execute ii-enquiries --remote --file=migrations/0001_ii_enquiries.sql
-- Contract: endpoint-storage-plan.md section 2 (insert commit = acceptance;
-- idempotency_key UNIQUE — a duplicate returns the original, writes nothing).
CREATE TABLE IF NOT EXISTS ii_enquiries (
  id              TEXT PRIMARY KEY,
  idempotency_key TEXT NOT NULL UNIQUE,
  created_at      TEXT NOT NULL,
  email           TEXT NOT NULL,
  name            TEXT,
  message         TEXT NOT NULL,
  source          TEXT NOT NULL,
  notify_status   TEXT NOT NULL DEFAULT 'pending',
  ip_hash         TEXT
);
CREATE INDEX IF NOT EXISTS idx_ii_enquiries_created ON ii_enquiries (created_at);
CREATE INDEX IF NOT EXISTS idx_ii_enquiries_ip_hash ON ii_enquiries (ip_hash, created_at);
