-- Sample migration only; production schema omitted.
-- Illustrates a small request + approval-history pattern (sanitized names).

CREATE TABLE IF NOT EXISTS sample_requests (
    id              BIGSERIAL PRIMARY KEY,
    request_code    VARCHAR(32) NOT NULL UNIQUE,
    requester_id    VARCHAR(64) NOT NULL,
    request_type    VARCHAR(64) NOT NULL,
    status          VARCHAR(32) NOT NULL DEFAULT 'submitted',
    note            TEXT,
    created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at      TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS sample_request_events (
    id              BIGSERIAL PRIMARY KEY,
    request_id      BIGINT NOT NULL REFERENCES sample_requests(id),
    actor_id        VARCHAR(64) NOT NULL,
    action          VARCHAR(32) NOT NULL, -- submit | approve | reject
    remark          TEXT,
    created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_sample_requests_status
    ON sample_requests (status);

CREATE INDEX IF NOT EXISTS idx_sample_request_events_request_id
    ON sample_request_events (request_id);
