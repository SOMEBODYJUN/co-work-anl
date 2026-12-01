"""Check frozen ordered inventories and reproduce the round029 mathematical controls."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[4]
WORK = Path("research/workspaces/ultimate-boss1-20261129")
A = WORK / "informed-a"
B = WORK / "informed-b"
FREEZES = Path("research/runs/ultimate-boss1-20261129/studio/freezes")
PINS = [
    ("MKC-ELLIPTIC-SCROLL-GLOBAL-CHAMBERS-AND-UNMARKED-TARGETS-V1-REV1",
     "4993157d366726af32736210d47d2fe4eb7703d7e5a5ec7d5de57b6e1d9a2a6f",
     "636774126d5cfe91c78197bd353ed3d0867dbe8554b5103dae429c573fd8bfaa",
     B / "elliptic_scroll_global_chambers_and_targets_r28.md"),
    ("MKC-ELLIPTIC-SCROLL-FREE-DIAGONAL-QUOTIENT-ORDINARY-CONES-V1-REV1",
     "3d5eaddc9ff6047c9bccd318232b0c054f637249d9da981803e3d501a36e8f32",
     "79dd317ed5c525609659d5a9cf62119998d2204b805ff03c6770ae3047e2d4fb",
     B / "elliptic_scroll_diagonal_quotient_r28.md"),
]


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def semantic(obj):
    return sha(json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",",":")).encode())


def frozen_inventory(name, pin, digest, source):
    path = FREEZES / name / (pin + ".json")
    body = (ROOT/path).read_bytes()
    obj = json.loads(body)
    assert sha(body) == digest and semantic(obj) == pin and obj["freeze_id"] == name
    ordered = []
    for ref in obj["content_refs"]:
        content = (ROOT/ref["path"]).read_bytes()
        assert sha(content) == ref["sha256"]
        ordered.append({**ref, "bytes":len(content)})
    assert (ROOT/source).read_bytes() == (ROOT/ordered[0]["path"]).read_bytes()
    return {"freeze_id":name,"raw_path":str(path),"raw_bytes":len(body),"raw_sha256":digest,
            "semantic_pin":pin,"authors":obj["authors"],"ordered_refs":ordered,
            "count":len(ordered),"total_bytes":sum(r["bytes"] for r in ordered)}


def replay(script):
    proc = subprocess.run([sys.executable, "-B", str(script)], cwd=ROOT, capture_output=True, check=True)
    assert proc.stderr == b"" and proc.stdout == (ROOT/script.with_suffix(".json")).read_bytes()
    return {"script":str(script),"bytes":(ROOT/script).stat().st_size,"sha256":sha((ROOT/script).read_bytes()),
            "stdout_bytes":len(proc.stdout),"stdout_sha256":sha(proc.stdout)}


if __name__ == "__main__":
    print(json.dumps({"frozen":[frozen_inventory(*p) for p in PINS],
                      "replays":[replay(p) for p in [A/"ramified_two_section_checks_r29.py",
                         A/"elliptic_scroll_chambers_independent_r29.py", B/"elliptic_scroll_global_chambers_checks_r28.py",
                         B/"elliptic_scroll_checks_r27.py", A/"elliptic_scroll_independent_checks_r28.py"]]},
                     ensure_ascii=False, indent=2))
