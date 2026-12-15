-- Runs once, when the database volume is first created.
CREATE EXTENSION IF NOT EXISTS vector;   -- pgvector

CREATE TABLE IF NOT EXISTS calculations (
    id          BIGSERIAL        PRIMARY KEY,
    operation   TEXT             NOT NULL,   -- add | subtract | multiply | + | - | *
    a           DOUBLE PRECISION NOT NULL,   -- first number entered
    b           DOUBLE PRECISION NOT NULL,   -- second number entered
    result      DOUBLE PRECISION NOT NULL,
    created_at  TIMESTAMPTZ      NOT NULL DEFAULT now()
);

CREATE INDEX IF NOT EXISTS idx_calculations_created_at ON calculations (created_at DESC);
