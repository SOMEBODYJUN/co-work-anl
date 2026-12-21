# K000079 marker lifecycle diagnostics

K79 retry2 Research produced a substantive 14,487-byte artifact with valid checkpoint prefix, source references, and transfer paths. Review dispatch was correctly stopped by the independent packet guard because the raw file still contained one `<!-- research-in-progress -->` marker at byte offset 198 in the immutable startup prefix and one EOF `<!-- research-complete -->`. The Research seat wrote a self-reported `research_guard_report` claiming in_progress=0, but raw file counting disproves it. The startup marker was never replaced, so this artifact cannot be accepted or manually repaired. No Review was dispatched and no commit was attempted.

Root cause is incomplete marker-finalization protocol at the Research seat. Clean retry must add a hard final shell/Python count check and perform the in-place marker replacement in the same file before reporting completion. Main and packet guards remain the independent source of truth.
