-- College Analysis operational database, schema version 1.
--
-- This database is a writable control and retrieval projection. The frozen
-- data/current/current_fusion.sqlite file remains read-only and is never
-- migrated in place.

PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS schema_meta (
    schema_name TEXT PRIMARY KEY,
    schema_version INTEGER NOT NULL,
    applied_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS source_families (
    family_id TEXT PRIMARY KEY,
    state TEXT NOT NULL CHECK (state IN ('pending','reserved','reading','locked','adjudicated','consumed','blocked','reopened')),
    source_count INTEGER NOT NULL DEFAULT 0,
    identity_status TEXT NOT NULL DEFAULT 'unresolved',
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL,
    note TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS source_documents (
    source_id TEXT PRIMARY KEY,
    family_id TEXT NOT NULL,
    thread_id TEXT NOT NULL,
    kind TEXT NOT NULL CHECK (kind IN ('article','comment','official','other')),
    title TEXT NOT NULL DEFAULT '',
    year INTEGER,
    body TEXT NOT NULL,
    metadata_json TEXT NOT NULL DEFAULT '{}',
    source_sha256 TEXT NOT NULL,
    imported_at TEXT NOT NULL,
    FOREIGN KEY (family_id) REFERENCES source_families(family_id)
);

CREATE INDEX IF NOT EXISTS idx_source_documents_family ON source_documents(family_id);
CREATE INDEX IF NOT EXISTS idx_source_documents_thread ON source_documents(thread_id);
CREATE INDEX IF NOT EXISTS idx_source_documents_kind ON source_documents(kind);

-- FTS5 is a retrieval aid. A hit is never evidence that two records describe
-- the same person or event. system_db.py also performs a literal fallback for
-- Chinese terms shorter than three characters.
CREATE VIRTUAL TABLE IF NOT EXISTS source_search USING fts5(
    title,
    body,
    content='source_documents',
    content_rowid='rowid',
    tokenize='unicode61 remove_diacritics 2'
);

CREATE VIRTUAL TABLE IF NOT EXISTS source_search_trigram USING fts5(
    title,
    body,
    content='source_documents',
    content_rowid='rowid',
    tokenize='trigram'
);

CREATE TABLE IF NOT EXISTS exposures (
    exposure_id TEXT PRIMARY KEY,
    family_id TEXT NOT NULL,
    source_id TEXT NOT NULL,
    actor TEXT NOT NULL,
    purpose TEXT NOT NULL,
    occurred_at TEXT NOT NULL,
    evidence_json TEXT NOT NULL DEFAULT '{}',
    FOREIGN KEY (family_id) REFERENCES source_families(family_id),
    FOREIGN KEY (source_id) REFERENCES source_documents(source_id)
);
CREATE INDEX IF NOT EXISTS idx_exposures_family ON exposures(family_id);
CREATE INDEX IF NOT EXISTS idx_exposures_source ON exposures(source_id);

CREATE TABLE IF NOT EXISTS questions (
    question_id TEXT PRIMARY KEY,
    state TEXT NOT NULL CHECK (state IN ('open','framed','searching','measured','adjudicating','adopted','conditional','parked','rejected','reopened')),
    origin TEXT NOT NULL,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS question_revisions (
    revision_id TEXT PRIMARY KEY,
    question_id TEXT NOT NULL,
    parent_revision_id TEXT,
    question_text TEXT NOT NULL,
    scope_text TEXT,
    current_judgment TEXT,
    alternatives_json TEXT NOT NULL DEFAULT '[]',
    next_evidence TEXT,
    decision_endpoint TEXT,
    revision_sha256 TEXT NOT NULL,
    created_at TEXT NOT NULL,
    FOREIGN KEY (question_id) REFERENCES questions(question_id),
    FOREIGN KEY (parent_revision_id) REFERENCES question_revisions(revision_id)
);
CREATE INDEX IF NOT EXISTS idx_question_revisions_question ON question_revisions(question_id, created_at);

CREATE TABLE IF NOT EXISTS runs (
    run_id TEXT PRIMARY KEY,
    mode TEXT NOT NULL CHECK (mode IN ('discovery','question','measurement','consumer')),
    purpose TEXT NOT NULL CHECK (purpose IN ('development','validation')),
    state TEXT NOT NULL CHECK (state IN ('planned','active','closed','failed')),
    repo_head TEXT NOT NULL,
    repo_branch TEXT NOT NULL,
    manifest_sha256 TEXT NOT NULL,
    method_json TEXT NOT NULL DEFAULT '{}',
    budget_json TEXT NOT NULL DEFAULT '{}',
    created_at TEXT NOT NULL,
    closed_at TEXT
);

CREATE TABLE IF NOT EXISTS run_sources (
    run_id TEXT NOT NULL,
    family_id TEXT NOT NULL,
    visibility TEXT NOT NULL CHECK (visibility IN ('allowed','known_material','blocked')),
    PRIMARY KEY (run_id, family_id),
    FOREIGN KEY (run_id) REFERENCES runs(run_id),
    FOREIGN KEY (family_id) REFERENCES source_families(family_id)
);

CREATE TABLE IF NOT EXISTS run_seats (
    run_id TEXT NOT NULL,
    seat TEXT NOT NULL,
    role TEXT NOT NULL,
    agent_id TEXT,
    model TEXT,
    reasoning_effort TEXT,
    context_sha256 TEXT,
    output_sha256 TEXT,
    visible_json TEXT NOT NULL DEFAULT '[]',
    recorded_at TEXT,
    PRIMARY KEY (run_id, seat),
    FOREIGN KEY (run_id) REFERENCES runs(run_id)
);

CREATE TABLE IF NOT EXISTS artifacts (
    artifact_id TEXT PRIMARY KEY,
    run_id TEXT,
    kind TEXT NOT NULL,
    path TEXT NOT NULL,
    sha256 TEXT NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('draft','locked','superseded','accepted')),
    payload_json TEXT NOT NULL DEFAULT '{}',
    created_at TEXT NOT NULL,
    FOREIGN KEY (run_id) REFERENCES runs(run_id)
);

CREATE TABLE IF NOT EXISTS claims (
    claim_id TEXT PRIMARY KEY,
    revision_id TEXT NOT NULL,
    run_id TEXT,
    statement TEXT NOT NULL,
    inference_bridge TEXT NOT NULL,
    scope_text TEXT NOT NULL,
    uncertainty TEXT NOT NULL,
    alternatives_json TEXT NOT NULL DEFAULT '[]',
    counterevidence_json TEXT NOT NULL DEFAULT '[]',
    would_change TEXT NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('candidate','conditional','adopted','rejected','superseded')),
    created_at TEXT NOT NULL,
    FOREIGN KEY (revision_id) REFERENCES question_revisions(revision_id),
    FOREIGN KEY (run_id) REFERENCES runs(run_id)
);

CREATE TABLE IF NOT EXISTS claim_evidence (
    claim_id TEXT NOT NULL,
    evidence_id TEXT PRIMARY KEY,
    source_id TEXT NOT NULL,
    field_name TEXT NOT NULL,
    quote_text TEXT NOT NULL,
    quote_start INTEGER,
    quote_end INTEGER,
    role TEXT NOT NULL CHECK (role IN ('support','counter','context')),
    speech_act TEXT NOT NULL,
    source_sha256 TEXT NOT NULL,
    FOREIGN KEY (claim_id) REFERENCES claims(claim_id),
    FOREIGN KEY (source_id) REFERENCES source_documents(source_id)
);

CREATE TABLE IF NOT EXISTS measurement_requests (
    request_id TEXT PRIMARY KEY,
    question_id TEXT,
    run_id TEXT,
    unit_definition TEXT NOT NULL,
    denominator_definition TEXT NOT NULL,
    time_window TEXT NOT NULL,
    condition_definition TEXT NOT NULL,
    endpoint_definition TEXT NOT NULL,
    missing_policy TEXT NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('requested','running','completed','rejected')),
    created_at TEXT NOT NULL,
    FOREIGN KEY (question_id) REFERENCES questions(question_id),
    FOREIGN KEY (run_id) REFERENCES runs(run_id)
);

CREATE TABLE IF NOT EXISTS measurement_results (
    result_id TEXT PRIMARY KEY,
    request_id TEXT NOT NULL,
    input_sha256 TEXT NOT NULL,
    dictionary_version TEXT NOT NULL,
    result_json TEXT NOT NULL,
    uncertainty_json TEXT NOT NULL DEFAULT '{}',
    created_at TEXT NOT NULL,
    FOREIGN KEY (request_id) REFERENCES measurement_requests(request_id)
);

CREATE TABLE IF NOT EXISTS consumer_revisions (
    consumer_revision_id TEXT PRIMARY KEY,
    consumer_id TEXT NOT NULL,
    claim_id TEXT NOT NULL,
    before_text TEXT NOT NULL,
    after_text TEXT NOT NULL,
    verification_text TEXT NOT NULL,
    input_sha256 TEXT NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('draft','consumed','rejected')),
    created_at TEXT NOT NULL,
    FOREIGN KEY (claim_id) REFERENCES claims(claim_id)
);

CREATE TABLE IF NOT EXISTS decision_contexts (
    context_id TEXT PRIMARY KEY,
    student_key TEXT NOT NULL,
    as_of TEXT NOT NULL,
    known_json TEXT NOT NULL,
    goals_json TEXT NOT NULL,
    options_json TEXT NOT NULL,
    constraints_json TEXT NOT NULL,
    risk_preference_json TEXT NOT NULL,
    created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS student_answers (
    answer_id TEXT PRIMARY KEY,
    context_id TEXT NOT NULL,
    claim_snapshot_sha256 TEXT NOT NULL,
    action_text TEXT NOT NULL,
    reasoning_text TEXT NOT NULL,
    tradeoffs_text TEXT NOT NULL,
    conditions_json TEXT NOT NULL,
    unknowns_json TEXT NOT NULL,
    triggers_json TEXT NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('draft','reviewed','published','withdrawn')),
    created_at TEXT NOT NULL,
    FOREIGN KEY (context_id) REFERENCES decision_contexts(context_id)
);

CREATE TABLE IF NOT EXISTS event_log (
    seq INTEGER PRIMARY KEY,
    event_id TEXT NOT NULL UNIQUE,
    event_type TEXT NOT NULL,
    entity_type TEXT NOT NULL,
    entity_id TEXT NOT NULL,
    occurred_at TEXT NOT NULL,
    actor TEXT NOT NULL,
    payload_json TEXT NOT NULL,
    prev_sha256 TEXT NOT NULL,
    sha256 TEXT NOT NULL UNIQUE
);

CREATE INDEX IF NOT EXISTS idx_events_entity ON event_log(entity_type, entity_id, seq);

INSERT OR IGNORE INTO schema_meta(schema_name, schema_version, applied_at)
VALUES ('college_system', 1, CURRENT_TIMESTAMP);
