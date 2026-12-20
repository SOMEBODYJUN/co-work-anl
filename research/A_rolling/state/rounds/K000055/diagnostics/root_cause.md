# K000055 Research stop diagnostic

K000055 is stopped before Review and `round-commit`. The run-root Research file exists and contains substantive work, but it violates the marker contract by retaining both state markers:

- line 9 `<!-- research-in-progress -->`
- line 62 `<!-- research-complete -->`

The packet contract requires replacing the in-progress marker so that only the completion marker remains. Review packet generation was attempted and correctly rejected the file with:

```text
DATA TOOL: Research is still marked in-progress; wait for <!-- research-complete --> before Review dispatch
```

No Review seat was dispatched, no decision or receipt exists, and the production DB was not changed. Main did not edit the Research artifact or remove a marker by hand, preserving the independent-seat boundary.

## Root cause

The Research seat appended the final delivery without removing its initial checkpoint marker. This is a completion-state transition failure after otherwise substantive research. The canonical output path was correct in this round.

## Permanent fix

1. Add a pre-Review watchdog that counts markers and refuses to dispatch when `research-in-progress` count is nonzero or `research-complete` count is not exactly one.
2. Make the Research task's final checklist explicit: replace, do not append, `<!-- research-in-progress -->` with `<!-- research-complete -->`, then run `grep -n '<!-- research-' "$RUN/research.md"` and verify one line only.
3. Add a post-seat validator that records marker counts in the node status and interrupts/requests correction before packet generation. A correction must be made by the same Research seat under the same task, not by Main.
4. Keep Review packet creation gated on the canonical path, non-empty file, exactly one completion marker, and zero in-progress markers.
