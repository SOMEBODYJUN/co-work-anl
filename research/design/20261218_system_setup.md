# System setup review and first implementation

This is an infrastructure change, not a research run. It records what the
College Analysis branch actually had and supplies the missing operational
foundation without rewriting frozen research assets.

## What was missing

The branch had a frozen, denormalized `data/current/current_fusion.sqlite`, a
small set of hand-written SQL queries, an event-log control plane, and several
adapter/replay scripts. It did not have a versioned operational schema or
migrations, one database that joined source families, exposure, questions,
runs, evidence, measurements and consumers, a rebuildable FTS projection, or a
registry that distinguished an upstream replay from a real local integration.
The external projects were therefore in mixed states: DocETL and SQLite had
replayable local code, recordlinkage and discern had upstream checks, while
Thematic Analysis, LLooM and Deep Agents were documented patterns without a
project adapter. The existing files did not justify saying that all of them
had been integrated.

## The setup now added

`data/schema/001_college_system.sql` is the first operational schema. It keeps
the frozen database separate and defines source families/documents, FTS5
indexes, exposures, questions and revisions, runs and seats, artifacts,
claims/evidence, measurement requests/results, consumer revisions, student
decision contexts/answers, and a hash-chained event log.

`data/schema/002_integrations.sql` records upstream revision, license, role,
input/output contract, adapter path, status and every recorded integration
run. `data/integrations/manifest.json` is the human-readable registry. Its
statuses are deliberately conservative: `planned` means there is no local
adapter, `replayed` means a fixture or upstream pipeline ran, and
`independently_checked` is reserved for a separate local check. A status is
never inferred from a README link.

`tools/system_db.py` is the deterministic entry point. It can initialize an
operational database from ordered migrations, import the original article and
comment JSONL without changing their SHA, rebuild both FTS5 projections,
search with a literal fallback for short Chinese terms, load the integration
registry, ingest the existing control events, and report schema/source/FTS/
integration status. The frozen `current_fusion.sqlite` is never opened for
writing.

The first implementation is intentionally a foundation. It does not claim
that an LLM was called, that an upstream project improved semantic judgments,
or that the A/B consumer loop is already validated. Those claims require
separate runs and remain represented as explicit statuses in the database.

## Verification boundary

The new tests use temporary SQLite files and tiny source fixtures. They verify
migration order, foreign-key constraints, source import, FTS rebuild/search,
integration status loading, and hash-chain event ingestion. The existing 68
repository tests remain the regression suite for the earlier control plane.
