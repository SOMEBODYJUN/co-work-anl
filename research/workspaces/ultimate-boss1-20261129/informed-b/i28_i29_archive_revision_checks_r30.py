"""Verify the two exact REV2 archive repairs against their immutable first commit.

Uses Git only to read historical blobs. Tests the missing-only restorer in a
temporary, initially empty repository-shaped directory and leaves the checkout alone.
"""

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
LIST = WORK / "records/i28_i29_archive_transport_v2_freezes.json"
LIST_HASH = "c8fe410dbdcd44f140d6f3c66dbe68e8b83d549690048222353b251619ac6e7d"
FIRST_COMMIT = "298769306fa9dbc9f82405dc824bfae5a6d6dd08"
RAW_HASH = "5b15cbfe3078c5caa352fd85cacc353391e4422ea49fdeb6eeeacbd3364bc11d"


def digest(raw):
    return sha256(raw).hexdigest()


def pin(value):
    return digest(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode())


def local(path):
    return (ROOT / path).read_bytes()


def historical(path):
    p = subprocess.run(["git", "show", f"{FIRST_COMMIT}:{path}"], cwd=ROOT, capture_output=True)
    return p.stdout if p.returncode == 0 else None


def checked(ref):
    raw = local(ref["path"])
    assert digest(raw) == ref["sha256"], ref["path"]
    if "revision_pin" in ref:
        assert pin(json.loads(raw)) == ref["revision_pin"]
    return raw


def restored(manifest):
    names = {x["path"]: x for x in manifest["all_three_exact_members"]}
    assert len(names) == 3
    arc, inv, helper = (manifest[k] for k in ("archive_ref", "inventory_ref", "restorer_ref"))
    for r in (arc, inv, helper):
        assert historical(r["path"]) == checked(r)
    assert json.loads(checked(inv))["members"] == manifest["all_three_exact_members"]
    assert all(historical(name) is None for name in names)
    with tarfile.open(fileobj=io.BytesIO(checked(arc)), mode="r:gz") as tf:
        assert set(tf.getnames()) == names.keys()
        copies = [tf.extractfile(name).read() for name in names]
    content = copies[0]
    assert all(raw == content for raw in copies)
    assert len(content) == 35477 and digest(content) == RAW_HASH and content.endswith(b"\n\n")
    with tempfile.TemporaryDirectory(dir=ROOT.parent) as temp:
        tree = Path(temp)
        for r in (arc, inv, helper):
            p = tree / r["path"]
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(checked(r))
        call = [sys.executable, "-B", str(tree / helper["path"])]
        first = subprocess.run(call, cwd=tree, capture_output=True, check=True)
        second = subprocess.run(call, cwd=tree, capture_output=True, check=True)
        assert first.stdout.count(b"restored ") == second.stdout.count(b"verified ") == 3
        assert all((tree / name).read_bytes() == content for name in names)
        damaged = tree / next(iter(names))
        damaged.write_bytes(content[:-1])
        third = subprocess.run(call, cwd=tree, capture_output=True)
        assert third.returncode != 0 and damaged.read_bytes() == content[:-1]
    return content, names


def main():
    list_raw = local(LIST)
    assert len(list_raw) == 10276 and digest(list_raw) == LIST_HASH
    packages = json.loads(list_raw)
    original_list = json.loads(historical(WORK / "records/reviewed_r25_r29_publications_freezes.json"))
    original_registry = json.loads(historical("research/registry.json"))
    objects = {o["object_id"]: o for o in original_registry["objects"]}
    materials = {m["path"]: m for m in original_registry["materials"]}
    active = list(original_registry["edge_files"])
    results = []
    for label, package in zip(("I28", "I29"), packages, strict=True):
        prior = package["old_package"]
        assert prior == next(r for r in original_list if r["key"] == package["key"])
        old_freeze = json.loads(checked(prior["freeze_receipt"]))
        assert historical(prior["freeze_receipt"]["path"]) == checked(prior["freeze_receipt"])
        new_freeze = json.loads(checked(package["freeze_receipt"]))
        art = json.loads(checked(package["artifact_receipt"]))
        old_art = json.loads(checked(prior["artifact_receipt"]))
        assert art["statement"] == old_art["statement"] and art["authors"] == old_art["authors"]
        assert new_freeze["authors"] == old_freeze["authors"]
        assert not (new_freeze["application_refs"] or new_freeze["unpaid_obligation_ids"]
                    or new_freeze["target_remaining"] or art["applications"])
        man = json.loads(local(package["transport_manifest"]))
        assert historical(man["old_registration_ref"]["path"]) == checked(man["old_registration_ref"])
        assert historical(man["old_publication_review_ref"]["path"]) == checked(man["old_publication_review_ref"])
        assert man["old_publication_freeze_ref"] == prior["freeze_receipt"]
        old_verdict = json.loads(checked(man["old_publication_review_ref"]))
        assert old_verdict["verdict"] == "approve" and old_verdict["reviewed_content_refs"] == old_freeze["content_refs"]
        source, raw_names = restored(man)
        raw_only = man["old_materialized_source_ref"]
        assert raw_only["path"] in raw_names and raw_only["sha256"] == digest(source)
        refs = new_freeze["content_refs"]
        assert {r["path"] for r in refs}.isdisjoint(raw_names)
        assert [r for r in old_freeze["content_refs"] if r not in refs] == [raw_only]
        new_repo = []
        total = 0
        for r in refs:
            actual = checked(r)
            total += len(actual)
            old = historical(r["path"])
            if old is None:
                new_repo.append(r["path"])
                assert actual.endswith(b"\n") and not actual.endswith(b"\n\n")
                assert all(line.rstrip() == line for line in actual.splitlines())
            else:
                assert old == actual
        expected_new = {art["note_ref"]["path"], package["transport_manifest"], package["batch"],
                        package["edge"], package["artifact_receipt"]["path"]}
        assert set(new_repo) == expected_new
        assert package["canonical_ref"] == prior["canonical_ref"] == man["unchanged_canonical_body_ref"]
        canonical = checked(package["canonical_ref"])
        assert canonical == historical(package["canonical_ref"]["path"])
        cp = json.loads(historical(prior["copy_manifest"]))
        n, m = cp["prefix_bytes"], cp["retained_source_bytes"]
        retained = canonical[n:n+m]
        assert digest(retained) == cp["retained_source_sha256"]
        assert len(canonical[n+m:]) == 185 and digest(canonical[n+m:]) == cp["suffix_sha256"]
        if label == "I28":
            assert retained.endswith(b"\n\n")
        for change in reversed(cp["changes"]):
            long, short = (b"]("+change[k].encode()+b")" for k in ("new","old"))
            assert retained.count(long) == change["count"]
            retained = retained.replace(long,short)
        expected = source if label == "I28" else historical(prior["complete_source_ref"]["path"])
        assert retained == expected and digest(retained) == prior["complete_source_ref"]["sha256"]
        batch, old_batch = (json.loads(local(item["batch"])) for item in (package,prior))
        new_object, = batch["objects"]
        obj, = old_batch["objects"]
        owner = new_object["object_id"]
        assert objects[owner] == obj
        assert {k for k in obj if obj[k] != new_object[k]} == set(man["object_change_allowlist"]) == {"version","evidence"}
        assert obj.keys() == new_object.keys() and (obj["version"],new_object["version"]) == (1,2)
        assert [r for r in obj["evidence"] if r not in new_object["evidence"]]==[raw_only]
        for k in ("archive_ref","inventory_ref","restorer_ref"):
            assert man[k] in new_object["evidence"] and man[k] in refs
        assert new_object["body"] == package["canonical_ref"]
        for mat in batch["materials"]:
            assert owner in mat["object_ids"] and "MKC-ULTIMATE" not in mat["object_ids"]
            if mat["path"] in materials:
                previous = materials[mat["path"]]
                assert previous["sha256"] == mat["sha256"]
                assert set(previous["object_ids"]) <= set(mat["object_ids"])
            materials[mat["path"]] = mat
        objects[owner] = new_object
        old_path, new_path = package["old_edge"], package["edge"]
        replacement = man["active_edge_replacement"]
        assert replacement["old_ref"]["path"] == old_path and replacement["new_path"] == new_path
        old_edge = json.loads(checked(replacement["old_ref"]))
        assert historical(old_path) == checked(replacement["old_ref"])
        new_edge = json.loads(local(new_path))
        different = {k for k in old_edge if old_edge[k] != new_edge[k]}
        assert different == {"edge_id","endpoint_pins","review_note","review_digest"}
        assert new_edge["kind"] == "motivates" and new_edge["relation_mode"] == "context"
        assert new_edge["source_ids"] == [owner] and new_edge["target_ids"] == ["MKC-ULTIMATE"]
        assert new_edge["endpoint_pins"] == {k:pin(objects[k]) for k in (owner,"MKC-ULTIMATE")}
        assert new_edge["evidence_pins"] == {r["path"]:digest(checked(r)) for r in new_edge["evidence"]}
        assert new_edge["review_digest"] == pin({k:v for k,v in new_edge.items() if
                                                k not in {"endpoint_pins","evidence_pins","review_digest"}})
        assert old_path in active and new_path not in active
        active[active.index(old_path)] = new_path
        results.append({"label":label, "refs":len(refs),"ordered_ref_bytes":total,
                        "direct_refs_already_in_first_commit":len(refs)-len(new_repo),
                        "new_direct_paths":new_repo,"canonical_bytes":len(canonical),
                        "recovered_original_bytes":len(retained),"retained_segment_bytes":m,
                        "mathematical_fields_equal":True,"proposed_material_rows":len(batch["materials"]),
                        "changed_edge_fields":sorted(different)})
    expected_owners = {r["old_package"]["artifact_id"].removesuffix("-PUBLICATION-V1") for r in packages}
    common = [man[k]["path"] for k in ("archive_ref","inventory_ref","restorer_ref")]
    assert all(expected_owners <= set(materials[p]["object_ids"]) for p in common)
    changes = {i for i,(a,b) in enumerate(zip(active,original_registry["edge_files"],strict=True)) if a!=b}
    assert len(changes) == 2
    return {"first_commit":FIRST_COMMIT,"freeze_list_sha256":LIST_HASH,"packages":results,
            "archive_sha256":man["archive_ref"]["sha256"],"archive_bytes":len(checked(man["archive_ref"])),
            "archive_members":len(raw_names),"raw_member_bytes":len(source),"raw_member_sha256":digest(source),
            "isolated_restorer":"restored three absent, verified three exact, refused an altered existing copy",
            "proposed_active_edge_replacements":len(changes),"other_active_edge_positions_unchanged":True,
            "actual_final_commit_gate":"belongs to Main after binding and installation"}


if __name__ == "__main__":
    print(json.dumps(main(),indent=2))
