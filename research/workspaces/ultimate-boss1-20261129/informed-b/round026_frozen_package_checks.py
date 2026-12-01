"""Read-only verification of both r26 review inputs and the archived preformat package."""
import hashlib
import json
import subprocess
import sys
import tarfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
BASE = Path("research/workspaces/ultimate-boss1-20261129")
RECORDS = BASE / "records"


def read(path):
    return (ROOT / path).read_bytes()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def get(ref, reader=read):
    data = reader(ref["path"])
    assert digest(data) == ref["sha256"], ref["path"]
    return data


def ordered(freeze):
    return freeze["content_refs"]


def verify_freeze(receipt, reader=read):
    data = get(receipt, reader)
    freeze = json.loads(data)
    pin = digest(json.dumps(freeze, sort_keys=True, separators=(",", ":"),
                            ensure_ascii=False).encode())
    assert pin == receipt["revision_pin"]
    refs = [{**item, "bytes": len(get(item, reader))} for item in ordered(freeze)]
    return freeze, {"freeze": receipt["freeze_id"], "revision": pin, "raw_sha256": digest(data),
                    "raw_bytes": len(data), "count": len(refs),
                    "total_content_bytes": sum(r["bytes"] for r in refs), "ordered_refs": refs}


def replaced_once(data, before, after):
    before, after = before.encode(), after.encode()
    assert data.count(before) == 1
    return data.replace(before, after)


def main():
    prefix = read(BASE/"informed-b/journal.md")[:60021]
    assert len(prefix) == 60021 and digest(prefix) == "81e423e42189311d92d0848b9ddde56745fc879800e15d166518dc71b5e70565"
    prime_receipt = json.loads(read(RECORDS/"fourfold_prime_conductor_threshold_extension_v1_freeze_receipt.json"))
    prime, prime_result = verify_freeze(prime_receipt)
    src = read(BASE/"informed-a/fourfold_prime_conductor_threshold_extension_r25.md")
    assert get(ordered(prime)[0]) == src and len(src) == 30817
    author_evidence = json.loads(read(RECORDS/"informed_a_round025_mathematical_replays.json"))["checks"]
    evidence = next(r for r in author_evidence if r["path"].endswith("fourfold_prime_threshold_checks_r25.py"))
    run = subprocess.run([sys.executable, "-B", str(ROOT/evidence["path"])],
                         capture_output=True, check=True)
    assert not run.stderr and digest(run.stdout) == evidence["stdout_sha256"]
    prime_result["replayed_checker_stdout_bytes"] = len(run.stdout)
    prime_result["replayed_checker_stdout_sha256"] = digest(run.stdout)
    pub_receipt = json.loads(read(RECORDS/"period_six_general_slice_cubic_matrix_publication_v1_format2_freeze.json"))
    publication, publication_result = verify_freeze(pub_receipt)
    manifest = json.loads(read(RECORDS/"period_six_general_slice_cubic_matrix_publication_v1_copy_manifest.json"))
    fmt = json.loads(read(RECORDS/"period_six_publication_format_revision_2.json"))
    canon = get(manifest["canonical_ref"])
    src = get(manifest["source_ref"])
    prefix, suffix = canon[:manifest["prefix_bytes"]], canon[manifest["prefix_bytes"]:]
    assert digest(prefix) == manifest["prefix_sha256"] and digest(suffix) == manifest["retained_source_sha256"]
    forward = src
    backward = suffix
    for move in manifest["changes"]:
        assert move["kind"] == "local-link-relocation" and move["count"] == 1
        get(move["target_ref"])
        assert (ROOT/manifest["canonical_ref"]["path"]).parent.joinpath(move["new"]).resolve() == (ROOT/move["target_ref"]["path"]).resolve()
        forward = replaced_once(forward, move["old"], move["new"])
        backward = replaced_once(backward, move["new"], move["old"])
    links_only = backward
    assert len(links_only) == len(src)-1 and links_only != src
    for change in manifest["whitespace_normalizations"]:
        assert change["before"] == change["after"][:-1]+" \n"
        forward = replaced_once(forward, change["before"], change["after"])
        backward = replaced_once(backward, change["after"], change["before"])
    assert forward == suffix and backward == src
    registration = json.loads(read(RECORDS/"period_six_general_slice_cubic_matrix_publication_v1_registration.json"))
    obj = registration["objects"][0]
    edge = json.loads(read("map/edges/mkc-ultimate-boss1-20261129/period_six_general_slice_cubic_matrix_context.json"))
    artifact = json.loads(get(publication["artifact_ref"]))
    note = get(artifact["note_ref"]).decode()
    conclusion = obj["statement"].removeprefix(obj["model"]+" ")
    assert conclusion != obj["statement"]
    assert artifact["statement"] == obj["statement"]
    assert conclusion == edge["explanation"]
    assert all(conclusion in surface for surface in (prefix.decode(), note))
    for s in ["For every geometric point on such a good general slice", "at a general point of each prime conductor surface",
              "No bound is asserted for every exceptional codimension-two fibre"]:
        assert s in conclusion
    for s in ("Exceptional codimension-two fibre lengths", "No existence of a length-ten exceptional fibre"):
        assert all(s in surface for surface in [prefix.decode(), note, obj["objections"], edge["review_note"],
                                                manifest["remaining_obligations"]])
    assert edge["relation_mode"] == "context"
    for material in registration["materials"]:
        get(material)
    revision_one = fmt["old_freeze"]
    archive = fmt["old_package_archive_ref"]
    get(archive)
    with tarfile.open(ROOT/archive["path"], "r:gz") as bundle:
        def old(path):
            return bundle.extractfile(str(path)).read()

        assert sorted(bundle.getnames()) == sorted(fmt["archive_contains_exact_old_refs"])
        frozen_one, historical = verify_freeze(revision_one, old)
        historical["archive_members"] = len(bundle.getnames())
        historical["archive_bytes"] = len(read(archive["path"]))
        historical["archive_sha256"] = archive["sha256"]
        historical["historical_members_with_different_current_bytes"] = [
            r["path"] for r in ordered(frozen_one) if read(r["path"]) != old(r["path"])]
        assert len(historical["historical_members_with_different_current_bytes"]) == 4
        old_manifest = json.loads(old(RECORDS/"period_six_general_slice_cubic_matrix_publication_v1_copy_manifest.json"))
        old_body = get(fmt["old_canonical_ref"], old)
        old_suffix = old_body[old_manifest["prefix_bytes"]:]
        old_reverse = old_suffix
        for move in old_manifest["changes"]:
            old_reverse = replaced_once(old_reverse, move["new"], move["old"])
        assert old_reverse == src and len(old_suffix) == len(suffix)+1
        line = fmt["changes"][0]
        assert replaced_once(suffix, line["after"], line["before"]) == old_suffix
        # Archived adverse source review and its immutable source freeze are separate from
        # unpublished publication REV1. All eleven of their original refs also verify.
        orig_ref = next(r for r in ordered(frozen_one) if "V1-REV1/671586" in r["path"])
        original = json.loads(get(orig_ref, old))
        for r in ordered(original):
            # The first content-addressed source note is not a V1-publication ref. Its
            # exact original manuscript is present inside the archive at the author path.
            if r["path"] in bundle.getnames():
                get(r, old)
            else:
                assert digest(src) == r["sha256"] and "artifact-notes" in r["path"]
        historical["original_adverse_source_freeze_refs"] = len(ordered(original))
    publication_result["copy"] = {
        "prefix_bytes": len(prefix), "prefix_sha256": digest(prefix),
        "retained_bytes": len(suffix), "retained_sha256": digest(suffix),
        "reverse_links_only_bytes": len(links_only), "reverse_links_only_sha256": digest(links_only),
        "reconstructed_source_bytes": len(backward), "reconstructed_source_sha256": digest(backward),
        "forward_and_back_complete": True, "standalone_surfaces": 5,
    }
    print(json.dumps({"prime": prime_result, "publication": publication_result,
                      "archived_publication_rev1": historical}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
