# Exact transport of the frozen I28 source

The normal preflight found a final blank line in the already frozen I28 source and its byte-identical completion-note and artifact-note snapshots. Each file is 35,477 bytes with SHA256 5b15cbfe3078c5caa352fd85cacc353391e4422ea49fdeb6eeeacbd3364bc11d. Editing these bytes would invalidate the old freeze and the exact inputs used by I29 and I30. The normal checkpoint's whitespace gate is unchanged.

The three complete raw files are instead preserved losslessly in [the exact source archive](../records/round028_frozen_trailing_newline_exact_sources.tar.gz), with [member names, byte lengths and raw hashes](../records/round028_frozen_trailing_newline_transport.json). Only these three raw working-tree paths are excluded from the text checkpoint; their archive, inventory and restoration helper are committed. The existing local files remain untouched and continue to verify against their original references. This is a transport decision, not a mathematical or editorial source revision.

On a fresh clone, before replaying I28/I29 or validating their historical source references, run the [exact restoration helper](materialize_round028_exact_sources.py):

~~~sh
python research/workspaces/ultimate-boss1-20261129/main/materialize_round028_exact_sources.py
~~~

It verifies the archive and every named member, writes only a missing expected file and refuses to overwrite a differing existing file. It neither extracts arbitrary archive paths nor rewrites any old record. The restored three files are deliberately raw local replay inputs; retain the compressed exact archive as their tracked representation. The checkpoint manifest and independent push verification distinguish ordinary tracked blobs from these three archive members. All proofs, failed attempts, old events and source hashes retain their original meaning.
