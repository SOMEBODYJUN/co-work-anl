"""Check H-series identities, scope, citations and issue a proposed A01 manifest."""
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
import sys

D = Path(__file__).resolve().parent
sys.path.insert(0, str(D.parents[1]))
from coverage import ROOT, read_jsonl, read_json, read_threads, relative, compare_materials


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def check_history(sid, thread, paths):
    ids = {part["source_id"] for part in thread}
    fingerprints = {}
    flags = []
    dual = False
    for name in paths:
        path = ROOT / name
        fingerprints[name] = sha(path)
        old = read_json(path)
        if path.parent.name == "m2":
            dual = True
            refs = old["input_first_refs"]
            if isinstance(refs, dict):
                refs = list(refs.values())
            for role in ["primary", "independent"]:
                p = path.parents[1] / role / f"{sid}.first.json"
                fingerprints[relative(p)] = sha(p)
                if sha(p) not in [r["sha256"] for r in refs]:
                    flags.append(role + "_ref")
                arm = read_json(p)
                assert arm["source_id"] == sid and arm["source_sha"] == thread[0]["sha"]
                assert set(arm["read_sources"]) == ids
            assert old["source_id"] == sid and old["source_sha"] == thread[0]["sha"]
            assert set(old["read_sources"]) == ids
        else:
            assert old["thread_id"] == sid
            p = path.parents[1] / "materials" / (sid + ".jsonl")
            fingerprints[relative(p)] = sha(p)
            assert compare_materials(read_jsonl(p), thread)
            for row in thread:
                used = sorted((v["start"], v["end"]) for v in old["reading_map"]
                              if v["source_id"] == row["source_id"] and v["status"] == "read")
                end = 0
                for a, b in used:
                    if a > end:
                        break
                    end = max(end, b)
                if end != len(row["text"]):
                    flags.append(path.parent.parent.name + ":" + row["source_id"] + ":map")
    return {"dual_first": dual, "legacy_sha256": fingerprints, "scope_check_notes": flags}


def main():
    assert sha(D/"cohort.csv") == "5443893a7f112ecc25bf6a8ad6e1e2441360689ba5ae1ce55b7093c7c3f7dd7d"
    with open(D/"cohort.csv", encoding="utf-8") as f:
        cohort = list(csv.DictReader(f))
    threads, _ = read_threads()
    blocked = set()
    for key in ("w03", "w04"):
        window = read_json(D.parents[1] / "batch_reports" / key / "window.json")
        for key, digest in window["sources"].items():
            assert sha(ROOT / "data/sources" / key) == digest
        blocked.update(e["source_id"] for e in window["window"])
    all_ids = [r["source_id"] for r in cohort]
    assert len(set(all_ids)) == len(cohort) == 138 and not blocked.intersection(all_ids)
    audit = {}
    raw = {}
    for r in cohort:
        sid = r["source_id"]
        thread = threads[sid]
        assert r["sha"] == thread[0]["sha"]
        assert len(thread) == int(r["document_count"])
        assert sum(len(p["title"] or "")+len(p["text"]) for p in thread) == int(r["chars_with_title"])
        audit[sid] = {"source_id":sid, **check_history(sid, thread, r["legacy_outputs"].split(" | "))}
        raw.update((part["source_id"], part) for part in thread)
    print("Structural notes", [r["scope_check_notes"] for r in audit.values() if r["scope_check_notes"]])
    files = {"audit.jsonl": "".join(json.dumps(v, ensure_ascii=False)+"\n" for v in audit.values())}
    import io
    for name, lo, hi in (("short",0,65),):
        buf = io.StringIO()
        writer = csv.writer(buf, lineterminator="\n")
        writer.writerow("source_id source_sha seed_batch document_count chars_with_title status claim_id disposition first_evidence query_log verification".split())
        stats = Counter()
        seen = set()
        for draft in sorted((D/"first").glob("h*.jsonl")):
            if not lo <= int(draft.stem[1:]) < hi:
                continue
            assert sha(draft) == draft.with_suffix(".sha256").read_text().split()[0]
            cmp = D / "comparison" / draft.name
            items = read_jsonl(draft)
            assert len(items) <= 8
            total = 0
            for row, final in zip(items, read_jsonl(cmp), strict=True):
                ix = int(row["judgment"][1:])
                c = cohort[ix]
                sid = row["source_id"]
                assert c["source_id"] == sid == final["source_id"] and sid not in seen
                assert final["old_readings"] == c["legacy_outputs"].split(" | ")
                assert row["read_sources"] == [p["source_id"] for p in threads[sid]]
                seen.add(sid)
                total += int(c["chars_with_title"])
                for q in row["evidence"]:
                    doc = raw[q["source_id"]]
                    assert doc["thread_id"] == sid and doc["sha"] == q["source_sha"]
                    assert doc[q["field"]][q["start"]:q["end"]] == q["quote"]
                stats.update({final["decision"]:1, "dual_first":int(audit[sid]["dual_first"]),
                              "threads":1, "comments":len(threads[sid])-1, "quotes":len(row["evidence"])})
                writer.writerow([sid, c["sha"], "history_"+name, c["document_count"], c["chars_with_title"],
                                 "complete_thread", "", final["comparison"], relative(draft), "", relative(cmp)])
            assert total <= 12000 or len(items) == 1
            stats.update(chars=total, packs=1)
        assert seen == set(all_ids[lo:hi])
        print(name, dict(stats))
        files["manifest_"+name+".csv"] = buf.getvalue()
    for name, value in files.items():
        if "--write" in sys.argv:
            (D/name).write_text(value, encoding="utf-8")
        else:
            assert (D/name).read_bytes() == value.encode(), name


if __name__ == "__main__":
    main()
