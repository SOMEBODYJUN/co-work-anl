# K81 marker contamination root cause

The Research seat appended `<!-- research-in-progress -->` to the end of a prose paragraph. The existing checkpoint prefix guard correctly preserved the immutable Main prefix, but it did not validate marker line boundaries. The malformed run was stopped before Review and commit, preserved unchanged, and will be retried from committed K80 after adding a standalone-marker guard.
