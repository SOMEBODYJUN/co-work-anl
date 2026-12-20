# K000055 marker lifecycle diagnostic

## Seat status

`research` seat stopped. No Review/decision/DB/Git work was performed in this diagnostic step.

## Observed marker state

The canonical run-root file is `../research.md` relative to this directory. The last marker-count command was:

```sh
grep -n '<!-- research-' co-work-college/research/A_rolling/state/rounds/K000055/research.md && wc -l -c co-work-college/research/A_rolling/state/rounds/K000055/research.md && tail -n 20 co-work-college/research/A_rolling/state/rounds/K000055/research.md
```

It showed two markers:

- `research-in-progress`: 1 occurrence at line 9
- `research-complete`: 1 occurrence at line 62

The required lifecycle state is exactly zero in-progress markers and exactly one completion marker. The file therefore remains invalid for Review dispatch despite containing the completion marker.

## Why completion was appended

The initial checkpoint was created with a `printf ... > research.md` write. A later checkpoint rewrite used `cat > research.md` and intentionally retained the in-progress marker. The substantive final delivery was then written with an append command, `cat >> research.md <<'EOF' ... <!-- research-complete --> ... EOF`. That append added the completion marker but did not replace the earlier in-progress marker. No subsequent `sed`, Python replacement, or equivalent write was executed to remove the earlier marker. This is a marker transition failure, not a missing completion write.

## Last writes and commands

1. Initial marker write: `printf '<!-- research-in-progress -->\\n' > .../K000055/research.md`.
2. Checkpoint rewrite: `cat > .../K000055/research.md <<'EOF' ... <!-- research-in-progress --> ... EOF`.
3. Final delivery append: `cat >> .../K000055/research.md <<'EOF' ... <!-- research-complete --> ... EOF`.
4. Last inspection: `grep -n '<!-- research-' .../research.md && wc -l -c .../research.md && tail -n 20 .../research.md`.

No change to `research.md` is made by this diagnostic artifact. The marker issue is recorded for Main's lifecycle handling, and this seat is stopped.
