"""Replay the H065+ adjudication ledger. Use --write to regenerate its CSV."""
import csv
from collections import Counter
from io import StringIO
import json
import hashlib
import sys

from verify import D, check_history, read_jsonl, read_threads, relative, sha


def baseline_claims():
    path = D / "baseline_remaining.json"
    assert sha(path) == "e0ffe437f83878917d2bb0195d75f262441bc4179a966515a674de66599f5603"
    baseline = json.loads(path.read_text(encoding="utf-8"))
    for name, digest in baseline["first_sha256"].items():
        assert sha(D / "first" / name) == digest
    # A01 updates mark earlier versions superseded. Only the status may change.
    versions = baseline["claim_versions"]
    current = {}
    for row in read_jsonl(D.parents[2] / "A01/claims.jsonl"):
        key = row["claim_id"]
        if versions.get(key) == row["version"]:
            assert key not in current
            stable = {k: v for k, v in row.items() if k != "status"}
            raw = json.dumps(stable, ensure_ascii=False, sort_keys=True).encode()
            current[key] = hashlib.sha256(raw).hexdigest()
    assert current == baseline["claim_sha256_without_status"]
    return versions


def main():
    path = D / "manifest_remaining.csv"
    writing = "--write" in sys.argv
    if writing:
        through = None
    else:
        with path.open(encoding="utf-8") as f:
            expected = list(csv.DictReader(f))
        through = int(sys.argv[sys.argv.index("--through") + 1]) if "--through" in sys.argv else 64 + len(expected)
        assert 84 <= through <= 64 + len(expected)

    assert sha(D / "cohort.csv") == "5443893a7f112ecc25bf6a8ad6e1e2441360689ba5ae1ce55b7093c7c3f7dd7d"
    with (D / "cohort.csv").open(encoding="utf-8") as f:
        cohort = list(csv.DictReader(f))
    prior = {r["source_id"]: r for r in read_jsonl(D / "audit.jsonl")}
    claims = baseline_claims()
    threads, _ = read_threads()
    buf = StringIO()
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerow("source_id source_sha seed_batch document_count chars_with_title status claim_id disposition first_evidence query_log verification".split())
    i = 65
    stats = Counter()
    for cmp in sorted((D / "comparison").glob("h*.jsonl")):
        start = int(cmp.stem[1:])
        if start < 65 or (through is not None and start > through):
            continue
        assert start == i
        first = D / "first" / cmp.name
        lock = first.with_suffix(".sha256")
        assert sha(first) == lock.read_text().split()[0]
        items = read_jsonl(first)
        assert 1 <= len(items) <= 8
        total = 0
        for row, final in zip(items, read_jsonl(cmp), strict=True):
            c = cohort[i]
            sid = c["source_id"]
            t = threads[sid]
            assert sid == row["source_id"] == final["source_id"]
            assert row["judgment"] == f"H{i:03d}" and row["reading"] and row["evidence"]
            assert row["read_sources"] == [p["source_id"] for p in t]
            assert c["sha"] == t[0]["sha"] and len(t) == int(c["document_count"])
            n = sum(len(p["title"] or "") + len(p["text"]) for p in t)
            assert n == int(c["chars_with_title"])
            total += n
            assert final["old_readings"] == c["legacy_outputs"].split(" | ")
            audit = check_history(sid, t, final["old_readings"])
            assert {"source_id": sid, **audit} == prior[sid]
            assert not audit["scope_check_notes"]
            assert final["decision"] in ("沿用", "候选补充", "修正") and final["comparison"]
            for x in final["against"]:
                assert claims[x["claim_id"]] == x["version"]
            docs = {p["source_id"]: p for p in t}
            for q in row["evidence"] + final.get("evidence", []):
                doc = docs[q["source_id"]]
                assert doc["sha"] == q["source_sha"] and q["quote"]
                assert doc[q["field"]][q["start"]:q["end"]] == q["quote"]
            writer.writerow([sid, c["sha"], "history_remaining", len(t), n, "complete_thread", "",
                             final["comparison"], relative(first), "", relative(cmp)])
            stats.update({final["decision"]: 1, "dual_first": int(audit["dual_first"]),
                          "threads": 1, "comments": len(t)-1, "quotes": len(row["evidence"]),
                          "added_quotes": len(final.get("evidence", []))})
            i += 1
        assert total <= 12000 or len(items) == 1
        stats.update(packs=1, chars=total)
    assert i >= 85
    if writing:
        tmp = path.with_suffix(".tmp")
        tmp.write_text(buf.getvalue(), encoding="utf-8")
        tmp.replace(path)
    else:
        assert i - 1 == through, "Use the last ID of a completed pack."
        assert list(csv.DictReader(StringIO(buf.getvalue()))) == expected[:i - 65]
        if len(expected) == i - 65:
            assert path.read_bytes() == buf.getvalue().encode()
    print("H065–H%03d" % (i-1), dict(stats), "pending", len(cohort)-i)


if __name__ == "__main__":
    main()
