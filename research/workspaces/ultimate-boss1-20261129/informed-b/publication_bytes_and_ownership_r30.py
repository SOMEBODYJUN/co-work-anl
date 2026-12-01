"""Replay the eleven frozen publication comparisons from a repository checkout."""

from hashlib import sha256
import json
from pathlib import Path
import tarfile

ROOT = Path(__file__).resolve().parents[4]
BASE = Path("research/workspaces/ultimate-boss1-20261129")
LEDGER = BASE / "records/reviewed_r25_r29_publications_freezes.json"
LIST_HASH = "5bb2d288606691507c79d4b71185c11194c83aa010fce89db95d6f80cb18f8c2"
EDITOR = "/root/mkc_elliptic_cube_ternary_domains_r30"
LABELS = "I25 I26 B25 A25 A26 I27 B26 I28 I29 A27 B27".split()


def digest(raw):
    return sha256(raw).hexdigest()


def read(path):
    return (ROOT / path).read_bytes()


def record(path):
    return json.loads(read(path))


def verify(ref):
    raw = read(ref["path"])
    assert digest(raw) == ref["sha256"], ref["path"]
    return raw


def archive_check(raw):
    path = BASE / "records/round028_frozen_trailing_newline_transport.json"
    manifest = record(path)
    verify(manifest["archive"])
    expected = {m["path"]: m for m in manifest["members"]}
    assert len(expected) == 3 and raw.endswith(b"\n\n")
    with tarfile.open(ROOT / manifest["archive"]["path"], "r:gz") as stream:
        assert set(stream.getnames()) == expected.keys()
        for name, m in expected.items():
            member = stream.getmember(name)
            assert member.isfile() and stream.extractfile(member).read() == raw
            assert verify(m) == raw and len(raw) == m["bytes"]
    return list(expected)


def run():
    raw_list = read(LEDGER)
    assert len(raw_list) == 30097 and digest(raw_list) == LIST_HASH
    packages = json.loads(raw_list)
    assert len(packages) == len(LABELS)
    materials = {m["path"]: m for m in record("research/registry.json")["materials"]}
    results = []
    for label, item in zip(LABELS, packages):
        receipt = item["freeze_receipt"]
        freeze = json.loads(verify(receipt))
        artifact = json.loads(verify(item["artifact_receipt"]))
        assert freeze["artifact_id"] == item["artifact_id"] == artifact["artifact_id"]
        assert freeze["authors"] == artifact["authors"] and EDITOR not in freeze["authors"]
        assert not any((artifact["applications"], freeze["application_refs"],
                        freeze["unpaid_obligation_ids"], freeze["target_remaining"]))
        refs = freeze["content_refs"]
        total_bytes = sum(len(verify(r)) for r in refs)
        manifest = record(item["copy_manifest"])
        source = verify(item["complete_source_ref"])
        text = verify(item["canonical_ref"])
        assert manifest["source_ref"] == item["complete_source_ref"]
        assert manifest["canonical_ref"] == item["canonical_ref"]
        n, m = manifest["prefix_bytes"], manifest["retained_source_bytes"]
        prefix, retained, suffix = text[:n], text[n:n+m], text[n+m:]
        assert (digest(prefix), digest(retained), digest(suffix)) == tuple(
            manifest[k] for k in ("prefix_sha256", "retained_source_sha256", "suffix_sha256"))
        assert len(suffix) == manifest["suffix_bytes"] and len(source) == manifest["source_bytes"]
        recovered = retained
        for change in reversed(manifest["changes"]):
            assert change["kind"] == "local-link-relocation"
            verify(change["target_ref"])
            short, long = (b"](" + change[k].encode() + b")" for k in ("old", "new"))
            assert recovered.count(long) == change["count"], long
            recovered = recovered.replace(long, short)
        assert recovered == source, label
        exact = manifest["exact_source_matches_in_approved_freeze"]
        assert exact and all(verify(r) == source for r in exact)
        statement = manifest["original_approved_statement"]
        for change in manifest["administrative_status_edits"]:
            assert statement.count(change["old"]) == change["count"]
            statement = statement.replace(change["old"], change["new"])
        assert " ".join(statement.split()) == manifest["new_statement"]
        assert manifest["new_statement"] in prefix.decode()
        effective, bearing = (record(item[k]) for k in ("source_review", "full_bearing_review"))
        assert effective["verdict"] == "approve"
        is_repaired = label in ("A27", "B26")
        assert (bearing["verdict"] == "changes-required") == is_repaired
        assert (effective != bearing) == is_repaired
        for review in (bearing, effective):
            assert review["independent"] and verify(review["report_ref"])
        assert any(r in effective["reviewed_content_refs"] for r in exact)
        batch, edge = (record(item[k]) for k in ("batch", "edge"))
        obj, = batch["objects"]
        owner = obj["object_id"]
        assert obj["body"] == item["canonical_ref"] and manifest["new_statement"] in obj["statement"]
        assert obj["model"] in prefix.decode() and obj["quantifiers"] in prefix.decode()
        assert edge["relation_mode"] == "context" and edge["kind"] == "motivates"
        assert edge["source_ids"] == [owner] and edge["target_ids"] == ["MKC-ULTIMATE"]
        assert "OPEN" in edge["roles"]["MKC-ULTIMATE"]
        assert edge["endpoint_pins"].keys() == {owner, "MKC-ULTIMATE"}
        for path, value in edge["evidence_pins"].items():
            verify({"path": path, "sha256": value})
        for new in batch["materials"]:
            verify(new)
            assert owner in new["object_ids"] and "MKC-ULTIMATE" not in new["object_ids"]
            old = materials.get(new["path"])
            if old:
                assert old["sha256"] == new["sha256"]
                assert set(old["object_ids"]) <= set(new["object_ids"])
            materials[new["path"]] = new
        archived = archive_check(source) if label == "I28" else []
        if archived:
            assert retained.endswith(b"\n\n") and suffix and not text.endswith(b"\n\n")
        if label == "I25":
            assert len(source) == 53389 and "independent/round025.md" in item["complete_source_ref"]["path"]
        results.append(dict(label=label, key=item["key"], freeze_pin=receipt["revision_pin"],
                            freeze_sha256=receipt["sha256"], refs=len(refs), ref_bytes=total_bytes,
                            source_bytes=len(source), prefix_bytes=n, retained_bytes=m,
                            suffix_bytes=len(suffix), material_owners_checked=len(batch["materials"]),
                            proof_authors=freeze["authors"], bearing=bearing["verdict"],
                            effective=effective["verdict"], archived_raw_paths=archived))
    return {"freeze_list_sha256": LIST_HASH, "packages": results,
            "ordered_ref_occurrences": sum(r["refs"] for r in results),
            "ordered_ref_bytes_with_repetitions": sum(r["ref_bytes"] for r in results),
            "source_bytes": sum(r["source_bytes"] for r in results)}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
