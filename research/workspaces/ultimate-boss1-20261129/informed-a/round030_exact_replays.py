"""Verify immutable inputs and reproduce the independent and original arithmetic outputs."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[4]
WORK = Path("research/workspaces/ultimate-boss1-20261129")
A = WORK / "informed-a"
B = WORK / "informed-b"


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def semantic(value):
    return digest(json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode())


def verified_freeze(receipt_file, expected_pin, source):
    receipt = json.loads((ROOT / WORK / "records" / receipt_file).read_bytes())
    raw = (ROOT / receipt["path"]).read_bytes()
    frozen = json.loads(raw)
    assert semantic(frozen) == receipt["revision_pin"] == expected_pin
    assert digest(raw) == receipt["sha256"]
    assert (ROOT / source).read_bytes() == (ROOT / frozen["content_refs"][0]["path"]).read_bytes()
    inventory = []
    for ref in frozen["content_refs"]:
        content = (ROOT / ref["path"]).read_bytes()
        assert digest(content) == ref["sha256"]
        inventory.append({**ref, "bytes": len(content)})
    wrapper_ref = frozen["artifact_ref"]
    wrapper_raw = (ROOT / wrapper_ref["path"]).read_bytes()
    assert digest(wrapper_raw) == wrapper_ref["sha256"]
    assert semantic(json.loads(wrapper_raw)) == wrapper_ref["revision_pin"]
    return {"freeze_id": frozen["freeze_id"], "authors": frozen["authors"], "path": receipt["path"],
            "revision_pin": expected_pin, "raw_sha256": digest(raw), "raw_bytes": len(raw),
            "wrapper": {**wrapper_ref, "bytes": len(wrapper_raw)}, "count": len(inventory),
            "total_bytes": sum(entry["bytes"] for entry in inventory), "ordered": inventory}


def replay(script):
    raw = (ROOT / script).read_bytes()
    proc = subprocess.run([sys.executable, "-B", str(script)], cwd=ROOT, capture_output=True, check=True)
    assert not proc.stderr
    expected = (ROOT / script.with_suffix(".json")).read_bytes()
    assert proc.stdout == expected
    return {"script": str(script), "bytes": len(raw), "sha256": digest(raw),
            "stdout_bytes": len(expected), "stdout_sha256": digest(expected)}


if __name__ == "__main__":
    incoming = verified_freeze("fourfold_ramified_two_section_residues_lifting_v1_freeze_receipt.json",
                               "a44fa695e37523151d283c5db3a239186e634ba1ad0379a808f86cb3c9a567b0",
                               A / "fourfold_ramified_two_section_residues_and_lifting_r29.md")
    reviewed = verified_freeze("sixfold_diagonal_quotient_all_bases_domains_targets_v1_freeze_receipt.json",
                               "9ef1ee917dcdd47b9a57273a7e4da705a4dc7e8cb18c34405293644501880715",
                               B / "sixfold_quotient_section_algebras_and_domains_r29.md")
    assert reviewed["raw_sha256"] == "d254fe349b8efdac75731669eba7f76cbb79153689d8593c8350388d37cac745"
    assert (reviewed["count"], reviewed["total_bytes"]) == (42, 569512)
    replays = [replay(script) for script in (
        A / "ramified_two_section_checks_r29.py", A / "positive_genus_two_section_checks_r30.py",
        B / "sixfold_congruence_and_target_checks_r29.py", A / "sixfold_all_bases_independent_r30.py")]
    print(json.dumps({"preceding_candidate": incoming, "bearing_review": reviewed, "replays": replays},
                     indent=2, ensure_ascii=False))
