# K000054 Research stop diagnostic

**Status**

K000054 is stopped before Review and `round-commit`. The production database was not changed. No `review.md`, `decision.json`, or receipt exists for this round. The Main seat must not manually move or complete the Research output.

## Observed files

- Canonical output required by the packet, `state/rounds/K000054/research.md`, is absent.
- A substantial draft was written to the wrong location, `state/rounds/K000054/packets/research/research.md` (6,952 bytes). It contains `## 首读检查点` and `<!-- research-in-progress -->`, but it is not the run-level Research artifact and is therefore not dispatchable to Review.
- `state/rounds/K000054/math_sem.txt` is 149,126 bytes and 734 lines. It is a broad semantic search result containing 122 JSON hits. It is an intermediate file only and was not promoted into a Research artifact.

## Exact query and prompt context

The Research seat reported this command, with output redirected to the run directory:

```sh
python3 /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/knowledge.py \
  --db /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/knowledge.sqlite \
  search 数学 --scope semantic --limit 500 --offset 0 \
  > /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000054/math_sem.txt
```

The command is a wide keyword search. It returned 122 records, from `K000001-dlut-rate-and-track-open` through seq-0 records such as `p13-11-partner-course-and-selection`, rather than a small set routed from the current thread. This is not a complete database export of all 345 semantic rows, but it is an unnecessarily broad semantic dump for this article and consumed the seat's early work.

The seat was dispatched with `fork_turns=none` and the packet at:

```text
/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000054/packets/research/context.md
```

The packet explicitly required the first write to be the run-level file and gave this output contract:

```text
Research 输出：.../state/rounds/K000054/research.md
```

The role task also explicitly said to write `research.md` in the round, not under `packets/research/`. The seat instead resolved `research.md` relative to the packet directory and wrote `packets/research/research.md`. Thus the seat did create a checkpoint, but at the wrong path. Main's canonical-path check correctly found no completed Research artifact and stopped the round. No Review seat was dispatched.

## Why no usable checkpoint existed

The checkpoint was not missing from the seat's work. It was written under the packet directory, which is a context/manifest directory and is not an allowed output location. Because `knowledge.py packet --role review` requires a non-empty run-level `research.md` and rejects an in-progress marker, the wrong-path file cannot be used to open Review. Main did not copy or repair it, preserving the independent-seat boundary and the stop-on-stall rule.

## Permanent fixes

1. Make every Research dispatch state the absolute canonical path twice, in the task and in a short first-line shell assertion: `RUN=.../state/rounds/K000054; OUT="$RUN/research.md"; test "$OUT" != .../packets/research/research.md;`.
2. Add a dispatch watchdog that checks within the first checkpoint interval for `$RUN/research.md` containing `<!-- research-in-progress -->`. If absent while any `packets/research/research.md` appears, interrupt the seat and record this exact path error before further work.
3. Add a packet preflight check that rejects or warns on any Research output written below `$RUN/packets/` and never treats packet files as role deliverables.
4. Require a narrow, question-derived search before semantic search. A broad `search 数学 --scope semantic --limit 500` must be replaced by category/keyword routes with a small limit and full-object reads for selected IDs. Save query commands under `$RUN/searches/` only after the canonical checkpoint exists.
5. Keep the existing Review gate. Generate the Review packet only when `$RUN/research.md` is non-empty and ends with `<!-- research-complete -->`. Never copy a wrong-path draft into the canonical artifact in Main.
6. On the next attempt, prepare a fresh K054 Research seat from the unchanged input and use a new packet. Do not reuse the interrupted seat's context or manually promote `packets/research/research.md`.

**Root cause classification**

- Primary: output path resolution error, writing under `packets/research/` instead of the run root.
- Contributing: broad semantic search before canonical checkpoint, caused by an unconstrained `数学` query with `--limit 500`.
- Boundary response: Main interrupted the seat and did not dispatch Review or commit.
