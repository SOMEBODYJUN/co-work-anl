"""Replay explicit source pins, both independent computations and the earlier checks."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[4]
WORK = Path("research/workspaces/ultimate-boss1-20261129")
A = WORK / "informed-a"
B = WORK / "informed-b"
RECORD = WORK / "records"
B_SCROLL = "anticanonical_pencil_degree_one_two_elliptic_scrolls_v1_freeze_receipt.json"
A_OLD = "fourfold_conductor_quadratic_cover_contact_sections_v1_freeze_receipt.json"
A_REV2 = "fourfold_conductor_quadratic_cover_contact_sections_v1_revision2_freeze_receipt.json"
PINS = {
    B_SCROLL: ("2c588eaefc97fb61490d90bd0608eb4bb6c84fb623c110f19949cd37e3cc0495",
               "6e062f8bdca5fd2cc56181e3b06b92a520b08215bd9b7f7a8452d1a71b401619", 23, 383423),
    A_OLD: ("f06ed5aa9304c66706483158c7635ea099661953446213a2df212a0b66851608",
            "190f9bc998b3573419e6e037ecebca445650171698b39283fc71a2623f8b1364", 32, 374331),
    A_REV2: ("0cefb32afa104293c9cdfa06fbecb453e6e9c9c7009df5ba58474a21a65f8560",
             "3a47c48c679aa03a1591a30f60fc30be52f214bd315815cf0e9ede8a8dc17595", 42, 458671),
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def semantic(obj):
    return digest(json.dumps(obj, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode())


def read_json(path):
    return json.loads((ROOT / path).read_bytes())


def inspect_freeze(receipt_name):
    rec = read_json(RECORD / receipt_name)
    body = (ROOT / rec["path"]).read_bytes()
    freeze = json.loads(body)
    pin, raw, count, total = PINS[receipt_name]
    assert semantic(freeze) == rec["revision_pin"] == pin and digest(body) == rec["sha256"] == raw
    entries = []
    for ref in freeze["content_refs"]:
        material = (ROOT / ref["path"]).read_bytes()
        assert digest(material) == ref["sha256"]
        entries.append({"path":ref["path"], "bytes":len(material), "sha256":ref["sha256"]})
    assert len(entries) == count and sum(entry["bytes"] for entry in entries) == total
    return {"freeze":rec, "freeze_bytes":len(body), "count":count, "total_bytes":total,
            "ordered_payloads":entries}


def check_program(script, expected=None):
    proc = subprocess.run([sys.executable, "-B", str(script)], cwd=ROOT, capture_output=True, check=True)
    assert not proc.stderr
    report = {"script":str(script), "script_bytes":(ROOT / script).stat().st_size,
              "script_sha256":digest((ROOT / script).read_bytes()),
              "stdout_bytes":len(proc.stdout), "stdout_sha256":digest(proc.stdout)}
    if expected:
        assert proc.stdout == (ROOT / expected).read_bytes()
        report["exact_saved_output"] = str(expected)
    return report


def main():
    freezes = {k:inspect_freeze(k) for k in PINS}
    source_a = A / "fourfold_conductor_quadratic_cover_and_contact_r27.md"
    source_b = B / "anticanonical_pencil_degree_one_two_elliptic_scrolls_r27.md"
    news = (ROOT / source_a).read_bytes()
    assert len(news) == 43743 and news == (ROOT / freezes[A_OLD]["ordered_payloads"][0]["path"]).read_bytes()
    assert news == (ROOT / freezes[A_REV2]["ordered_payloads"][25]["path"]).read_bytes()
    assert (ROOT / source_b).read_bytes() == (ROOT / freezes[B_SCROLL]["ordered_payloads"][0]["path"]).read_bytes()
    new_note = (ROOT / WORK / "main/conductor_quadratic_source_wrapper_revision2_r27.md").read_bytes()
    assert new_note == (ROOT / freezes[A_REV2]["ordered_payloads"][0]["path"]).read_bytes()
    original = read_json(freezes[A_OLD]["freeze"]["path"])
    corrected = read_json(freezes[A_REV2]["freeze"]["path"])
    old_stmt = read_json(original["artifact_ref"]["path"])["statement"]
    new_stmt = read_json(corrected["artifact_ref"]["path"])["statement"]
    assert "is excluded when q(X)=0" in old_stmt
    assert "excludes only the additional full-nef-dimension alternative n_X(P)=4" in new_stmt
    dec = read_json(RECORD / "review_fourfold_conductor_quadratic_cover_contact_sections_r27.json")
    assert dec["verdict"] == "changes-required" and dec["reviewed_content_refs"] == original["content_refs"]
    assert semantic(dec) == "1e38d0099da9d95865cc0d29e7082f2694d9a14e71f2be4d7f16861d089c2c7d"
    root_replay = read_json(RECORD / "conductor_quadratic_r27_root_replay.json")
    old_runs = {Path(r["checker"]).name:r for r in root_replay["replays"]}
    replays = [
        check_program(A / "conductor_quartic_lifting_checks_r28.py", A / "conductor_quartic_lifting_checks_r28.json"),
        check_program(A / "conductor_triangle_derivations_r28.py", A / "conductor_triangle_derivations_r28.json"),
        check_program(A / "elliptic_scroll_independent_checks_r28.py", A / "elliptic_scroll_independent_checks_r28.json"),
        check_program(B / "elliptic_scroll_checks_r27.py", B / "elliptic_scroll_checks_r27.json"),
        check_program(A / "fourfold_conductor_quadratic_checks_r27.py"),
        check_program(WORK / "main/conductor_quadratic_root_checks_r27.py"),
    ]
    for run in replays[-2:]:
        prior = old_runs[Path(run["script"]).name]
        prior_digest = digest(prior["stdout"].encode("utf-8"))
        assert prior_digest == run["stdout_sha256"] and prior["sha256"] == run["script_sha256"]
        run["historical_stdout_sha256"] = prior_digest
    return {"frozen_snapshots":freezes, "replays":replays, "bearing_claim_scope":"separate written proofs and exact version reviews"}


if __name__ == "__main__":
    print(json.dumps(main(), ensure_ascii=False, indent=2))
