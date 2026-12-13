"""Read-only, post-adjudication route replay. Use Python 3 with -B."""
import hashlib
import json
from pathlib import Path
import sys

BASE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BASE / "tools"))
from phase_costs import summary

P = ("primary",)
I = ("independent",)
EXTRA = P + ("m0", "m0_extra")
INFORMED = P + ("m1",)
FUSION = P + I + ("m2",)


def check(item):
    raw = (BASE / item["path"]).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == item["sha256"], item["path"]
    return raw


def read():
    rows, comments = {}, set()
    for directory in ("holdout_eval_v8", "main_v8/adjudication", "main_v9/adjudication"):
        for path in (BASE / "analysis" / directory).glob("[0-9][0-9]-*.json"):
            row = json.loads(path.read_text())
            i = row["position"]
            assert i not in rows
            rows[i] = row
            article = json.loads(check(row["original"]))
            assert article["article"]["source_id"] == row["source_id"]
            if article["comments"]:
                comments.add(i)
            for item in row["locked_artifacts"]:
                assert len(check(item).decode()) == item["artifact_chars"]
    assert set(rows) == set(range(1, 25))
    return rows, comments


def replay(rows, comments, sample, route, other=None):
    records, misses = [], []
    total = 0
    for i in sorted(sample):
        row = rows[i]
        take = route if i in comments or other is None else other
        cells = row["coverage"][take[-1]]["targets"]
        assert set(cells) <= {"1", "p"} and len(cells) == row["targets"]
        total += len(cells)
        misses.extend((i, j) for j, x in enumerate(cells, 1) if x != "1")
        selected = [d for d in row["locked_artifacts"] if d["arm"] in take]
        assert sorted(d["arm"] for d in selected) == sorted(take)
        records.extend(selected)
    result = summary(records)
    assert result["files"] == result["files_with_display_counter"] == result["files_with_valid_interval"]
    print(route[-1], other[-1] if other else "all", f"{total-len(misses)}/{total}",
          result["recorded_input_display_chars"], result["artifact_chars"],
          round(result["actor_interval_union_seconds_sum"], 2), "partial", misses)
    return set(misses)


def main():
    rows, comments = read()
    common = {i for i, row in rows.items() if all(row["coverage"].values())}
    assert set(rows) - common == {2}
    print("Full set. Columns: route, fallback, full, input chars, file chars, actor seconds, partial.")
    for route in (P, I, INFORMED, FUSION):
        replay(rows, comments, rows, route)
    for sample in (common, common & comments, common - {3}):
        print("Source positions", sorted(sample))
        p, i, e, m, f = [replay(rows, comments, sample, route)
                         for route in (P, I, EXTRA, INFORMED, FUSION)]
        replay(rows, comments, sample, FUSION, EXTRA)
        print("P partials, full in both I and extra", len(p-i-e),
              "I only", sorted((p & e)-i), "extra only", sorted((p & i)-e),
              "neither", sorted(p & i & e), "M2 alone vs all others", sorted((p & i & e & m)-f))


if __name__ == "__main__":
    main()
