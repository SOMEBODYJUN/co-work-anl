-- Versioned registry for external projects and the local adapters that use them.
-- A row marked replayed or adapted is evidence about the recorded run only; it
-- is not a claim that the upstream project solves the College Analysis task.

CREATE TABLE IF NOT EXISTS integrations (
    integration_id TEXT PRIMARY KEY,
    project_name TEXT NOT NULL,
    upstream_url TEXT NOT NULL,
    pinned_revision TEXT NOT NULL,
    version TEXT NOT NULL DEFAULT '',
    license TEXT NOT NULL DEFAULT '',
    role TEXT NOT NULL,
    source_path TEXT NOT NULL,
    adapter_path TEXT NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('planned','upstream_verified','replayed','adapted','independently_checked','retired')),
    input_contract TEXT NOT NULL,
    output_contract TEXT NOT NULL,
    limitation TEXT NOT NULL,
    updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS integration_runs (
    run_id TEXT PRIMARY KEY,
    integration_id TEXT NOT NULL,
    stage TEXT NOT NULL CHECK (stage IN ('upstream_example','upstream_tests','adapter','independent_check','semantic_trial')),
    status TEXT NOT NULL CHECK (status IN ('planned','running','passed','failed','not_run')),
    command_text TEXT NOT NULL,
    input_sha256 TEXT NOT NULL DEFAULT '',
    output_sha256 TEXT NOT NULL DEFAULT '',
    artifact_path TEXT NOT NULL DEFAULT '',
    model_calls INTEGER NOT NULL DEFAULT 0,
    started_at TEXT,
    finished_at TEXT,
    note TEXT NOT NULL DEFAULT '',
    FOREIGN KEY (integration_id) REFERENCES integrations(integration_id)
);

CREATE INDEX IF NOT EXISTS idx_integration_runs_project ON integration_runs(integration_id, stage);

INSERT OR IGNORE INTO schema_meta(schema_name, schema_version, applied_at)
VALUES ('college_integrations', 1, CURRENT_TIMESTAMP);
