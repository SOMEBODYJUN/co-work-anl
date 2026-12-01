"""Replay the publication comparison. All archive access is read-only in memory."""
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import re
import tarfile


ROOT = Path(__file__).resolve().parents[4]
WORK = Path("research/workspaces/ultimate-boss1-20261129")
RECORDS = WORK / "records"
FAMILY = "fivefold_slot_multiplicity_fourfold_signed_axes_publication_v2"
RECEIPT = RECORDS / (FAMILY + "_format2_freeze_receipt.json")


def digest(data):
    return sha256(data).hexdigest()


def pin(obj):
    return digest(json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode())


def read(path):
    return (ROOT / path).read_bytes()


def checked(ref, fetch=read):
    data = fetch(ref["path"])
    assert digest(data) == ref["sha256"], ref
    return data


def audit():
    receipt = json.loads(read(RECEIPT))
    raw = checked(receipt)
    freeze = json.loads(raw)
    assert pin(freeze) == receipt["revision_pin"]
    refs = freeze["content_refs"]
    bundle = [checked(ref) for ref in refs]
    note, canonical, src = bundle[:3]
    manifest = json.loads(bundle[5])
    archive_ref, format_record = refs[40], json.loads(bundle[41])
    assert format_record["archive_ref"] == archive_ref
    old_freeze_ref = format_record["old_freeze_ref"]
    old_approval_ref = format_record["old_publication_review_ref"]
    with tarfile.open(ROOT / archive_ref["path"], "r:gz") as archive:
        members = archive.getmembers()
        expected = format_record["archived_refs"]
        assert len(members) == len(expected) == 52
        assert {m.name for m in members} == {r["path"] for r in expected}
        assert all(m.isfile() for m in members)
        original = {r["path"]: checked(r, lambda p: archive.extractfile(p).read()) for r in expected}
        cached = original.__getitem__
        old_freeze = json.loads(checked(old_freeze_ref, cached))
        assert pin(old_freeze) == format_record["old_freeze_revision_pin"]
        old_approval = json.loads(checked(old_approval_ref, cached))
        assert pin(old_approval) == format_record["old_publication_review_revision_pin"]
        assert old_approval["freeze_revision_pin"] == pin(old_freeze) and old_approval["verdict"] == "approve"
        assert old_approval["reviewed_content_refs"] == old_freeze["content_refs"]
        old_bytes = [checked(r, cached) for r in old_freeze["content_refs"]]
        assert checked(old_approval["report_ref"], cached) == bundle[44]
        assert old_bytes[1] == checked(format_record["old_canonical_ref"], cached)
        previous = old_bytes[1]
        old_edge, old_obj = json.loads(old_bytes[41]), json.loads(old_bytes[40])["objects"][0]
        old_artifact = json.loads(old_bytes[42])
    assert len(old_bytes) == 43 and sum(map(len, old_bytes)) == 618555
    print("current / archived ordered inputs:", len(bundle), sum(map(len,bundle)), len(old_bytes), sum(map(len,old_bytes)))
    print("archive members / size of their unpacked bytes:", len(original), sum(map(len, original.values())))
    old_lines, new_lines = previous.splitlines(True), canonical.splitlines(True)
    assert len(old_lines) == len(new_lines) and old_lines[13].endswith(b" \n")
    assert old_lines[:13] == new_lines[:13] and old_lines[14:] == new_lines[14:]
    offset = sum(map(len,old_lines[:14])) - 2
    assert canonical == previous[:offset] + previous[offset+1:] and previous[offset] == 32
    assert canonical[:offset] + b" " + canonical[offset:] == previous
    head = src.splitlines(keepends=True)[0]
    start, old_start = canonical.index(head), previous.index(head)
    assert (start,old_start) == (8772,8773)
    retained = canonical[start:]
    assert offset < start and previous[old_start:] == retained
    assert digest(retained) == manifest["retained_source_sha256"] and len(retained) == 43953
    assert digest(canonical[:start]) == manifest["prefix_sha256"]
    transformed, reversed_copy = src, retained
    cpath = (ROOT/refs[1]["path"]).parent
    spath = (ROOT/refs[2]["path"]).parent
    for relocation in manifest["changes"]:
        od, nd = relocation["old"], relocation["new"]
        old, new = [b"("+x.encode()+b")" for x in (od,nd)]
        assert transformed.count(old) == reversed_copy.count(new) == 1
        assert (spath/od).resolve() == (cpath/nd).resolve() == (ROOT/relocation["target_ref"]["path"]).resolve()
        checked(relocation["target_ref"])
        transformed, reversed_copy = transformed.replace(old,new), reversed_copy.replace(new,old)
    assert len(manifest["changes"]) == 4 and transformed == retained and reversed_copy == src
    links = lambda b: re.findall(rb'\]\((https?://[^ )]+)\)', b)
    assert len(links(src)) == 12 and links(src) == links(retained)
    print("canonical deleted byte zero-based offset / prefix / body:", offset, start, len(retained))
    registration, edge, art = map(json.loads,bundle[-3:])
    obj, = registration["objects"]
    changed = lambda a,b: {k for k in (a.keys()|b.keys()) if a.get(k) != b.get(k)}
    assert changed(old_obj, obj) == {"body","evidence","version"} and obj["version"] == 2 and old_obj["version"] == 1
    assert changed(old_edge, edge) == {"endpoint_pins","evidence_pins","review_digest","evidence"}
    assert old_artifact["statement"] == art["statement"] == obj["statement"]
    assert note.startswith(old_bytes[0]) and b"Format revision 2" in note[len(old_bytes[0]):]
    model, outcome = obj["model"], edge["explanation"]
    assert model+" "+outcome == obj["statement"] and edge["conditions"] == " ".join([model]+obj["assumptions"])
    for body in (note,canonical[:start]):
        for part in (model,outcome,obj["quantifiers"],obj["objections"]):
            assert part.encode() in body
    assert edge["kind"] == "motivates" and edge["relation_mode"] == "context" and edge["premises_mode"] == "all"
    assert edge["endpoint_pins"][obj["object_id"]] == pin(obj)
    target = next(o for o in json.loads(read("research/registry.json"))["objects"] if o["object_id"] == "MKC-ULTIMATE")
    assert edge["endpoint_pins"]["MKC-ULTIMATE"] == old_edge["endpoint_pins"]["MKC-ULTIMATE"] == pin(target)
    assert edge["review_digest"] == pin({k:v for k,v in edge.items() if k not in {"endpoint_pins","evidence_pins","review_digest"}})
    assert edge["evidence_pins"] == {r["path"]:digest(checked(r)) for r in edge["evidence"]}
    for r in [obj["body"],*obj["evidence"],*registration["materials"],art["note_ref"],*art["publication_refs"],*art["evidence_refs"]]:
        checked(r)
    assert Fraction(56,256**3) == Fraction(7,2097152)
    assert Fraction(60,256**4) == Fraction(15,1073741824)
    print("object / context digest / parent:",pin(obj),edge["review_digest"],pin(target))
    print("object evidence / materials / artifact evidence:",len(obj["evidence"]),len(registration["materials"]),len(art["evidence_refs"]))
    return freeze, bundle


if __name__ == "__main__":
    audit()
