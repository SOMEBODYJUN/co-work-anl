# College-analyses source bundle

This directory is a byte-preserving extraction of the user-supplied research bundle. It is an input snapshot, not a verified conclusion set.

- Archive SHA-256: `57fa60e8e69a64315def41654a1c1bfb77215378635e1ef28d9cd2ac8ffacf89`
- Brief SHA-256: `3f40dfe1cb8a1b224f9dc8a0d5097fe296363f71b6d0662ca174bc77105fb12f`
- Included: root-level documents/tables, `corpus_v3.jsonl`, `corpus_v3_manifest.csv`, `corpus_md/`, and `database/` scripts/data.
- Omitted: the archive's `tools/` snapshots and generated `site/`; the six upstream projects are tracked as Git submodules under `../upstream/` from their public repositories.

## Source status

The raw corpus is retained for audit. The v3 file has 2,234 valid physical LF-delimited JSON records. Two bodies contain a total of 11 literal Unicode U+2028 separators, which must be preserved. The older normalizer treated these as physical record breaks. Reproduction and input hashes are documented in `../corpus/README.md` and `../method/source_integrity_correction.md`.

`corpus_v2.jsonl` and the existing generated CSVs remain historical/reference inputs. Version and provenance fields in the canonical output make that distinction explicit.
