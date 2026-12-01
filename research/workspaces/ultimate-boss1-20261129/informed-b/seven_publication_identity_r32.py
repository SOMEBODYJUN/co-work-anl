"""Verify the exact seven proposed publications and their material ownership at handoff."""
from collections import Counter
from hashlib import sha256
import io
import json
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile

ROOT = Path(__file__).resolve().parents[4]
WORK = Path("research/workspaces/ultimate-boss1-20261129")
RUN = Path("research/runs/ultimate-boss1-20261129")
LIST = WORK / "records/reviewed_r28_r31_publications_freezes.json"
BASELINE = "e027e4c8eee96267662f6acb259b2642b10c71f4"
LIST_HASH = "e436e33348a6e3914f3ce1124eebea86d11cee1ee0fd57cd693f57f8ed14de37"
EDITOR = "/root/mkc_two_generator_gluing_and_positive_genus_audit_r32"
LABELS = ("A29", "I30", "A28", "B28-global", "B28-quotient", "B29", "I31")


def digest(data):
    return sha256(data).hexdigest()


def semantic(obj):
    return digest(json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode())


def raw(path):
    return (ROOT / path).read_bytes()


def load(path):
    return json.loads(raw(path))


def check(ref, archived=None):
    path = ref["path"]
    data = archived[path] if archived and path in archived else raw(path)
    assert digest(data) == ref["sha256"], path
    if "revision_pin" in ref:
        assert semantic(json.loads(data)) == ref["revision_pin"]
    return data


def refs_in(node):
    if isinstance(node, list):
        for entry in node:
            yield from refs_in(entry)
    elif isinstance(node, dict):
        if "path" in node and "sha256" in node:
            yield node
        for entry in node.values():
            yield from refs_in(entry)


def read_archived(package):
    transport = load(package["archived_inputs_manifest"])
    arc, inv, helper = transport["archive_inventory_and_missing_only_restorer"]
    inv_obj = json.loads(check(inv))
    assert check(arc) == check(inv_obj["archive"])
    members = {}
    with tarfile.open(fileobj=io.BytesIO(check(arc)), mode="r:gz") as t:
        names = [m["path"] for m in inv_obj["members"]]
        assert sorted(t.getnames()) == sorted(names) and len(names) == 3
        for member in inv_obj["members"]:
            name = member["path"]
            assert t.getmember(name).isfile()
            data = t.extractfile(name).read()
            assert digest(data) == member["sha256"] == transport["expected_raw_source_sha256"]
            assert len(data) == member["bytes"] == transport["expected_raw_source_bytes"]
            assert data.endswith(b"\n\n") and not data.endswith(b"\n\n\n")
            members[name] = data
    with tempfile.TemporaryDirectory(dir=ROOT.parent) as d:
        directory = Path(d)
        for ref in (arc, inv, helper):
            dest = directory / ref["path"]
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(check(ref))
        cmd = [sys.executable, "-B", str(directory / helper["path"])]
        first = subprocess.run(cmd, cwd=directory, capture_output=True, check=True)
        second = subprocess.run(cmd, cwd=directory, capture_output=True, check=True)
        assert first.stdout.count(b"restored ") == second.stdout.count(b"verified ") == 3
        assert all((directory / name).read_bytes() == data for name, data in members.items())
        wrong = directory / names[0]
        wrong.write_bytes(members[names[0]][:-1])
        bad = subprocess.run(cmd, cwd=directory, capture_output=True)
        assert bad.returncode and wrong.read_bytes() == members[names[0]][:-1]
    assert all(x["path"] in members for x in transport["raw_source_refs_represented_by_archive"])
    return members, transport


def report():
    baseline = json.loads(subprocess.check_output(
        ["git", "show", BASELINE + ":research/registry.json"], cwd=ROOT))
    materials = {m["path"]: m for m in baseline["materials"]}
    parent = next(o for o in baseline["objects"] if o["object_id"] == "MKC-ULTIMATE")
    data = raw(LIST)
    assert len(data) == 20222 and digest(data) == LIST_HASH
    results = []
    for label, p in zip(LABELS, json.loads(data)["packages"], strict=True):
        f = json.loads(check(p["freeze_receipt"]))
        a = json.loads(check(p["artifact_receipt"]))
        staged = load(p["artifact_record"])
        assert all(a[k] == v for k, v in staged.items() if k != "note_ref")
        assert check(a["note_ref"]) == check(staged["note_ref"])
        assert f["authors"] == a["authors"] and EDITOR not in f["authors"]
        assert not (f["application_refs"] or f["unpaid_obligation_ids"] or f["target_remaining"])
        refs = f["content_refs"]
        assert len(set(r["path"] for r in refs)) == len(refs)
        assert refs == [a["note_ref"]] + a["evidence_refs"] + a["publication_refs"] + refs[-7:]
        assert refs[-7]["path"] == p["artifact_receipt"]["path"]
        count = sum(len(check(ref)) for ref in refs)
        arch, trans = ({}, {})
        if "archived_inputs_manifest" in p:
            arch, trans = read_archived(p)
            assert all(ref in refs for ref in trans["archive_inventory_and_missing_only_restorer"])
            assert all(ref["path"] not in arch for ref in refs)
        m = load(p["copy_manifest"])
        src, canon = (check(p[k]) for k in ("complete_source_ref", "canonical_ref"))
        assert (m["source_ref"], m["canonical_ref"]) == (p["complete_source_ref"], p["canonical_ref"])
        n, h = m["prefix_bytes"], m["retained_source_bytes"]
        head, body, tail = canon[:n], canon[n:n+h], canon[n+h:]
        assert list(map(digest, (head,body,tail))) == [m[k+"_sha256"] for k in ("prefix","retained_source","suffix")]
        assert (len(src), len(tail)) == (m["source_bytes"], m["suffix_bytes"])
        for c in reversed(m["changes"]):
            assert c["kind"] == "local-link-relocation"
            check(c["target_ref"], arch)
            for loc, name in (("complete_source_ref", "old"), ("canonical_ref", "new")):
                link_path = (ROOT / p[loc]["path"]).parent / c[name]
                assert link_path.resolve() == (ROOT / c["target_ref"]["path"]).resolve()
            long, short = (b"](" + c[k].encode() + b")" for k in ("new", "old"))
            assert body.count(long) == c["count"] and body.count(short) == 0
            body = body.replace(long,short)
        assert body == src
        source_reviews = []
        for mt, pt in (("full_bearing_review_ref","full_bearing_review"),("effective_review_ref","source_review")):
            assert m[mt]["path"] == p[pt] and m[mt] in refs
            review = json.loads(check(m[mt]))
            orig_path = RUN / "studio/freezes" / review["freeze_id"] / (review["freeze_revision_pin"]+".json")
            orig = load(orig_path)
            assert semantic(orig) == review["freeze_revision_pin"]
            assert review["independent"] and review["reviewer_agent_id"] not in orig["authors"]
            assert review["reviewed_content_refs"] == orig["content_refs"]
            for ref in orig["content_refs"]:
                check(ref, arch)
            report_data = check(review["report_ref"])
            assert review["report_ref"] in refs and len(report_data) > 2000
            source_reviews.append((review,orig))
        (bearing,_), (effective,orig) = source_reviews
        assert effective["verdict"] == "approve"
        assert (bearing["verdict"] == "changes-required") == (label == "A29")
        assert all(r in orig["content_refs"] and check(r, arch) == src for r in m["exact_source_matches_in_approved_freeze"])
        original_artifact = json.loads(check(orig["artifact_ref"]))
        st = original_artifact["statement"]
        assert st == m["original_approved_statement"]
        for x in m["administrative_status_edits"]:
            assert st.count(x["old"]) == x["count"]
            st = st.replace(x["old"], x["new"])
        assert " ".join(st.split()) == m["new_statement"]
        batch, edge = (load(p[k]) for k in ("batch","edge"))
        obj, = batch["objects"]
        owner = obj["object_id"]
        assert obj["body"] == p["canonical_ref"]
        assert obj["statement"] == a["statement"] == obj["model"]+" "+m["new_statement"]
        assert all(x.encode() in head for x in (obj["model"],m["new_statement"],obj["quantifiers"],obj["scope"],m["remaining_obligations"]))
        assert edge["kind"] == "motivates" and edge["relation_mode"] == "context"
        assert edge["source_ids"] == [owner] and edge["target_ids"] == ["MKC-ULTIMATE"]
        assert edge["explanation"] == m["new_statement"] and "OPEN" in edge["roles"]["MKC-ULTIMATE"]
        assert edge["endpoint_pins"] == {owner:semantic(obj),"MKC-ULTIMATE":semantic(parent)}
        assert edge["review_digest"] == semantic({k:v for k,v in edge.items() if k not in ("endpoint_pins","evidence_pins","review_digest")})
        assert edge["evidence_pins"] == {r["path"]:digest(check(r)) for r in edge["evidence"]}
        assert batch["edge_files"] == [] and a["publication_refs"][1]["path"] == p["edge"]
        for mat in batch["materials"]:
            check(mat)
            path = mat["path"]
            prev = set(materials.get(path,{}).get("object_ids",[]))
            assert owner in mat["object_ids"] and "MKC-ULTIMATE" not in mat["object_ids"]
            assert prev <= set(mat["object_ids"]), (label,path)
            if path in materials:
                assert materials[path]["sha256"] == mat["sha256"]
            materials[path] = mat
        archived_hits = Counter()
        if arch:
            pending = list(refs)
            seen = set()
            while pending:
                ref = pending.pop()
                path = ref["path"]
                if path in seen or not path.endswith(".json"):
                    continue
                seen.add(path)
                value = json.loads(check(ref,arch))
                for child in refs_in(value):
                    if child["path"] in arch:
                        check(child,arch)
                        archived_hits[child["path"]] += 1
                    elif child["path"].startswith(str(RUN / "studio")) and child["path"].endswith(".json"):
                        pending.append(child)
            assert archived_hits and all(archived_hits[r["path"]] for r in trans["raw_source_refs_represented_by_archive"])
        results.append(dict(label=label,refs=len(refs),ordered_ref_bytes=count,source_bytes=len(src),
                            prefix_bytes=n,relocated_body_bytes=h,suffix_bytes=len(tail),
                            relocations=sum(c["count"] for c in m["changes"]),material_rows=len(batch["materials"]),
                            full_report_bytes=len(check(bearing["report_ref"])),full_bearing=bearing["verdict"],
                            effective=effective["verdict"],original_authors=orig["authors"],
                            administrative_edits=m["administrative_status_edits"],
                            archive_hash=trans.get("expected_raw_source_sha256"),archived_nested_occurrences=dict(sorted(archived_hits.items()))))
    return dict(handoff_sha256=LIST_HASH,ownership_baseline=BASELINE,packages=results,
                ordered_ref_occurrences=sum(x["refs"] for x in results),
                ordered_bytes_with_repetitions=sum(x["ordered_ref_bytes"] for x in results),
                recovered_source_bytes=sum(x["source_bytes"] for x in results))


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))
