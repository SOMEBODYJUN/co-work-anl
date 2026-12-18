# Operational database

The files under `data/current/` are frozen source data and must stay read
only. The writable operational database is generated here (or at another
explicit path) by `tools/system_db.py`; SQLite files in this directory are
ignored by Git.

```sh
python3 tools/system_db.py --db data/runtime/college_system.sqlite init
python3 tools/system_db.py --db data/runtime/college_system.sqlite import-sources
python3 tools/system_db.py --db data/runtime/college_system.sqlite load-integrations
python3 tools/system_db.py --db data/runtime/college_system.sqlite ingest-events
python3 tools/system_db.py --db data/runtime/college_system.sqlite status
```

`import-sources` loads the article and comment JSONL into the operational
`source_documents` table and rebuilds both FTS5 projections. Short Chinese
terms use the literal verifier in addition to FTS5. A retrieval hit is only a
candidate; it does not merge people or establish a claim.
