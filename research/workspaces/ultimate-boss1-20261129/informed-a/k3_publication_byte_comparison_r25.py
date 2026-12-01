"""Independent forward/reverse and binding checks for the two exact editions."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re

STUDIO = Path("research/runs/ultimate-boss1-20261129/studio")
VERSIONS = (
    ("ad9dbc09e5f5e45973169d87a76eb77731bf0c61174d43155b3170e3d4b574b3",
     "e5f9a9fbc48d18f3dffccb0e8eb66c70cd8fe5b2e3796594da9f1ac8f428ddf7"),
    ("4775edc28054c0ecf921ed9e8aa376ac724466260938b16b2aaa5d4185d4a8a0",
     "60b1602089e1844fc022987c002ac361daa05415a202c2f6822314abc7154d88"),
)


def digest(b):
    return sha256(b).hexdigest()


def pin(j):
    return digest(json.dumps(j, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode())


def read_ref(ref):
    p = Path(ref["path"])
    data = p.read_bytes()
    assert digest(data) == ref["sha256"], p
    return data


def destinations(data):
    return [p.decode() for p in re.findall(rb"\]\(([^()\s]+)\)", data)
            if b":" not in p and not p.startswith(b"#")]


def compare(version, raw):
    frozen, = (STUDIO / "freezes").glob("*/" + version + ".json")
    data = frozen.read_bytes()
    f = json.loads(data)
    assert digest(data) == raw and pin(f) == version
    refs = f["content_refs"]
    parts = [read_ref(ref) for ref in refs]
    note, canonical, source, report, review, manifest = parts[:6]
    m = json.loads(manifest)
    prefix, body = canonical[:m["prefix_bytes"]], canonical[m["prefix_bytes"]:]
    assert digest(prefix) == m["prefix_sha256"] and digest(body) == m["retained_source_sha256"]
    assert len(body) == m["retained_source_bytes"] and len(source) == m["source_bytes"]
    assert read_ref(m["source_ref"]) == source and read_ref(m["canonical_ref"]) == canonical
    assert Counter(destinations(source)) == {c["old"]: c["count"] for c in m["changes"]}
    assert Counter(destinations(body)) == {c["new"]: c["count"] for c in m["changes"]}
    before, after = source, body
    for c in m["changes"]:
        old, new = (("]("+c[key]+")").encode() for key in ("old", "new"))
        assert before.count(old) == after.count(new) == c["count"]
        src_dir = Path(refs[2]["path"]).parent
        dst_dir = Path(refs[1]["path"]).parent
        assert (src_dir / c["old"]).resolve() == (dst_dir / c["new"]).resolve() == Path(c["target_ref"]["path"]).resolve()
        read_ref(c["target_ref"])
        before, after = before.replace(old, new), after.replace(new, old)
    assert before == body and after == source
    d = json.loads(review)
    assert pin(d) == Path(refs[4]["path"]).stem and read_ref(d["report_ref"]) == report
    assert d["independent"] and d["verdict"] == "approve"
    source_freeze = json.loads((STUDIO/"freezes"/d["freeze_id"]/(d["freeze_revision_pin"]+".json")).read_bytes())
    assert pin(source_freeze) == d["freeze_revision_pin"] and source_freeze["content_refs"] == d["reviewed_content_refs"]
    source_parts = [read_ref(x) for x in source_freeze["content_refs"]]
    assert source in source_parts
    a = json.loads(read_ref(f["artifact_ref"]))
    assert pin(a) == f["artifact_ref"]["revision_pin"] and a["state"] == "established"
    assert read_ref(a["note_ref"]) == note
    for r in a["evidence_refs"]+a["publication_refs"]:
        read_ref(r)
    reg, edge = [json.loads(read_ref(r)) for r in a["publication_refs"]]
    o, = reg["objects"]
    assert o["statement"] == a["statement"] == o["model"] + " " + edge["explanation"]
    for unit in (o["model"], edge["explanation"], o["quantifiers"], o["objections"]):
        assert unit.encode() in note and unit.encode() in prefix
    assert all(t.encode() in prefix and t in edge["conditions"] for t in o["assumptions"])
    assert read_ref(o["body"]) == canonical and reg["edge_files"] == []
    for r in o["evidence"] + reg["materials"]:
        read_ref(r)
    assert edge["kind"] == "motivates" and edge["relation_mode"] == "context"
    assert edge["source_ids"] == [o["object_id"]] and edge["target_ids"] == ["MKC-ULTIMATE"]
    parent, = (o for o in json.loads(Path("research/registry.json").read_bytes())["objects"] if o["object_id"]=="MKC-ULTIMATE")
    assert edge["endpoint_pins"] == {o["object_id"]:pin(o), parent["object_id"]:pin(parent)}
    assert edge["evidence_pins"] == {r["path"]:digest(read_ref(r)) for r in edge["evidence"]}
    assert edge["review_digest"] == pin({k:v for k,v in edge.items() if k not in {"endpoint_pins","evidence_pins","review_digest"}})
    print(f["freeze_id"],len(refs),sum(map(len,parts)),"source refs",len(source_parts),sum(map(len,source_parts)))
    print("bytes freeze/prefix/body/recovered",len(data),len(prefix),len(body),len(after),"local destinations",len(destinations(body)))
    print("source review",pin(d),digest(report),"raw",digest(review))
    print("object",pin(o),"edge",edge["review_digest"],"material/evidence",len(reg["materials"]),len(o["evidence"]))


if __name__ == "__main__":
    for revision, raw_hash in VERSIONS:
        compare(revision, raw_hash)
