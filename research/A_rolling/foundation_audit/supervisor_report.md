# Supervisor K0 foundation repair gate

- Verdict: **ACCEPT_APPLY**
- Reviewed: 2026-12-20T12:00:03.396170+00:00
- Production DB was modified by this supervisor: **no**
- Formal article started by this supervisor: **no**
- Production DB SHA256 at review: `4be938f07e3d2d3c7ab6cadb5ead0d20b477aec023476956f413c5a918415839`

## What was independently checked

- All **22** proposed `semantic_records` are present at `seq=0`. Their current data exactly matches the proposal's `original_data`. Each proposed patch adds only `evidence_status`. The existing `status` remains `open`; `kind`, `text`, `source_blocks`, and `consolidation_origin` are preserved.
- **75** source-evidence coordinates were checked against the `blocks` and `sources` tables. IDs, fields, ordinal ranges, and excerpts resolve to the production source text.
- All **13** inherited Claims resolve to the exact current `claim_id/version → report_id@version` pair in production. Each has zero K0 semantic links. No new Claim, report, category link, or semantic link is justified by this review.
- The production database currently remains at the pilot round only, with 269 K0 semantic records and no formal article started.

## Decision

**ACCEPT_APPLY**. The repair proposal is safe to apply under the constraints below. This is an application authorization for the repair only. It is not permission to start the first article yet.

## Application constraints

1. Open one SQLite transaction on the production K0 database. Before each update, compare the stored JSON to the proposal's `original_data`. Add only `data.evidence_status`. Preserve all original fields and `status=open`.
2. Persist the 13 inheritance registrations in foundation-audit metadata with the exact current Claim version and report reference, `k0_semantic_link_count=0`, and `inheritance_status=legacy_inherited_no_k0_link`. Do not fabricate semantic links or regenerate Claims.
3. Do not load report bodies or the 86 historical versions into the first-article context. Report bodies remain on-demand by `report_id@version`.
4. Keep the formal article gate blocked until application readback is complete.

## Mandatory post-application readback

- Read back all 22 rows and verify non-empty `evidence_status`, `status=open`, unchanged `kind/text/source_blocks`, and count 269.
- Read back all 13 Claim/report mappings and verify zero K0 semantic links.
- Re-resolve all source IDs and excerpts.
- Run SQLite integrity and foreign-key checks.
- Verify no new rounds and `completed_articles=0`.
- Save an application receipt with database hashes and all IDs.
- Only after these checks may the gate become accepted and allow the first formal article.

The first article remains **blocked now**.
