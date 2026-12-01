"""Audit live REV3 and both archived publication inputs without writing the registry."""
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import sys
import tarfile


ROOT = Path(__file__).resolve().parents[4]
RECORDS = ROOT / "research/workspaces/ultimate-boss1-20261129/records"
FAMILY = "fivefold_slot_multiplicity_fourfold_signed_axes_publication_v2"
sys.path.insert(0, str(ROOT/"tools"))
from research_runtime import load


def digest(data):
    return sha256(data).hexdigest()


def pin(data):
    return digest(json.dumps(data,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode())


def live(path):
    return (ROOT / path).read_bytes()


def verified(ref, reader=live):
    b = reader(ref["path"])
    assert digest(b) == ref["sha256"]
    return b


def unpack(ref, inventory, reader=live):
    with tarfile.open(fileobj=BytesIO(verified(ref,reader)),mode="r:gz") as tar:
        names = [m.name for m in tar.getmembers() if m.isfile()]
        assert set(names) == {r["path"] for r in inventory} and len(names)==len(inventory)
        return {r["path"]:verified(r,lambda p:tar.extractfile(p).read()) for r in inventory}


def main():
    receipt = json.loads((RECORDS/(FAMILY+"_history3_freeze_receipt.json")).read_bytes())
    raw = verified(receipt)
    freeze = json.loads(raw)
    assert pin(freeze) == receipt["revision_pin"]
    new = [verified(r) for r in freeze["content_refs"]]
    history = json.loads(new[47])
    old = unpack(history["archive_ref"], history["archived_refs"])
    read2 = old.__getitem__
    orig = json.loads(verified(history["old_freeze_ref"],read2))
    approval = json.loads(verified(history["old_publication_review_ref"],read2))
    assert pin(orig) == history["old_freeze_revision_pin"] == approval["freeze_revision_pin"]
    assert pin(approval) == history["old_publication_review_revision_pin"]
    assert approval["reviewed_content_refs"] == orig["content_refs"] and approval["verdict"] == "approve"
    assert verified(approval["report_ref"],read2) == new[50]
    former = [verified(ref,read2) for ref in orig["content_refs"]]
    format2 = json.loads(former[41])
    first = unpack(format2["archive_ref"],format2["archived_refs"],read2)
    read1 = first.__getitem__
    original = json.loads(verified(format2["old_freeze_ref"],read1))
    revision1 = [verified(ref,read1) for ref in original["content_refs"]]
    assert new[1] == former[1] and len(new[1]) == 52725
    offset = 5127
    assert revision1[1] == new[1][:offset]+b" "+new[1][offset:]
    assert former[1][8772:] == revision1[1][8773:] and len(former[1][8772:])==43953
    assert new[1:45] == former[1:45]
    newreg, edge3, artifact3 = map(json.loads,new[-3:])
    oldreg, edge2, artifact2 = map(json.loads,former[-3:])
    newobj, = newreg["objects"]
    oldobj, = oldreg["objects"]
    assert {k for k in newobj if newobj[k]!=oldobj[k]} == {"evidence"}
    wanted = freeze["content_refs"][45:51]
    assert newobj["evidence"] == oldobj["evidence"]+wanted
    assert history["restored_evidence_refs"] == wanted[:1]
    assert {k for k in edge3 if edge3[k]!=edge2[k]} == {"endpoint_pins"}
    assert edge3["endpoint_pins"][newobj["object_id"]] == pin(newobj)
    assert edge3["endpoint_pins"]["MKC-ULTIMATE"] == edge2["endpoint_pins"]["MKC-ULTIMATE"]
    assert edge3["review_digest"] == edge2["review_digest"]
    assert edge3["conditions"] == " ".join([newobj["model"]]+newobj["assumptions"])
    assert artifact3["statement"] == artifact2["statement"] == newobj["statement"] == newobj["model"]+" "+edge3["explanation"]
    assert new[0].startswith(former[0]) and b"Historical ownership revision 3" in new[0][len(former[0]):]
    assert all(row in newreg["materials"] for row in oldreg["materials"])
    reg = json.loads(live("research/registry.json"))
    for field, key in (("objects","object_id"),("materials","path")):
        existing = {item[key]:item for item in reg[field]}
        existing.update({item[key]:item for item in newreg[field]})
        reg[field]=list(existing.values())
    checked, rows = load(ROOT,provided=reg,verify=True)
    edge_refs={r["path"]:digest(verified(r)) for r in edge3["evidence"]}
    assert edge3["evidence_pins"] == edge_refs
    assert all(pin(rows[id_]) == wanted for id_,wanted in edge3["endpoint_pins"].items())
    print("live REV3 inputs / total / raw freeze bytes",len(new),sum(map(len,new)),len(raw))
    print("archived REV2 files / total / ordered / bytes",len(old),sum(map(len,old.values())),len(former),sum(map(len,former)))
    print("archived REV1 files / ordered / bytes",len(first),len(revision1),sum(map(len,revision1)))
    print("object evidence / materials / pin / edge",len(newobj["evidence"]),len(newreg["materials"]),pin(newobj),edge3["review_digest"])
    print("merged registry passes full byte and owner validation",len(checked["objects"]),len(checked["materials"]))


if __name__ == "__main__":
    main()
