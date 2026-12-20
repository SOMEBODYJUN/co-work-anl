# K000058 marker lifecycle diagnostics

- Initial checkpoint: created the run-root `research.md` with exactly one `<!-- research-in-progress -->` marker, as required.
- Intermediate cause of two markers: during the staged final append, I accidentally added a second `<!-- research-in-progress -->` marker at the end instead of leaving the original checkpoint marker in place. This was a duplicate write error during phase assembly, not a second checkpoint or a research-result rewrite.
- Final cleanup: I edited the same run-root file, removed all `<!-- research-in-progress -->` markers, removed any pre-existing complete marker before appending, and appended exactly one `<!-- research-complete -->` as the final line.
- The research content was not rewritten wholesale. It was written in staged appends, then marker-only cleanup was applied to the same file.
- Final verification: in-progress count `0`, complete count `1`, and the complete marker is the final line.
