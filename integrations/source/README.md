# College-analyses source bundle

This directory is a byte-preserving extraction of the user-supplied research bundle. It is an input snapshot, not a verified conclusion set.

- Archive SHA-256: `57fa60e8e69a64315def41654a1c1bfb77215378635e1ef28d9cd2ac8ffacf89`
- Brief SHA-256: `3f40dfe1cb8a1b224f9dc8a0d5097fe296363f71b6d0662ca174bc77105fb12f`
- Included: root-level documents/tables, `corpus_v3.jsonl`, `corpus_v3_manifest.csv`, `corpus_md/`, and `database/` scripts/data.
- Omitted: the archive's `tools/` snapshots and generated `site/`; the six upstream projects are tracked as Git submodules under `../upstream/` from their public repositories.

## Source status

The raw corpus is retained for audit. It is not safe to feed directly to an analyzer: the supplied `corpus_v3.jsonl` contains malformed physical lines and several derived tables disagree with the README counts. Run `python -m integrations.bridge.normalize --input integrations/source/corpus_v3.jsonl --output integrations/normalized/corpus.jsonl` to create the canonical, repair-logged JSONL used by the adapters. The normalizer never invents missing facts; it either parses a record, repairs a line break from the matching Markdown source, or records the document as quarantined.

`corpus_v2.jsonl` and the existing generated CSVs remain historical/reference inputs. Version and provenance fields in the canonical output make that distinction explicit.
