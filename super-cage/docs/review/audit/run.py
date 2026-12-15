"""Run legacy component diagnostics; these cannot pass target boundary acceptance."""

import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone

AUDIT = Path(__file__).resolve().parent
ROOT = AUDIT.parents[3]
AUDIT_PATH = AUDIT.relative_to(ROOT).as_posix()
SCOPES = ("super-cage", ".github/workflows", f":(exclude){AUDIT_PATH}")
SUITES = (
    ("history.py", "E3", ("S-01", "S-02")),
    ("attachments.py", "E3", ("F-01",)),
    ("receipts.mjs", "E3", ("L-01.status-503", "L-01.replaced", "F-07")),
    ("receipts-downloads.py", "E3", ("F-02",)),
    ("platform_probe.py", "E1", ("L-02-source", "L-02-target")),
)
STATUSES = {"PASS", "FAIL", "BLOCKED", "UNVERIFIED", "NOT_APPLICABLE"}


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT).decode().rstrip("\n")


def revision():
    changes = git("status", "--porcelain=v1", "--untracked-files=all", "--", *SCOPES)
    if changes:
        raise ValueError("Commit or isolate changes to tracked product sources before taking evidence.")
    return git("rev-parse", "HEAD")


def run_suite(name, level, required, ref, env):
    path = AUDIT / "cases" / name
    node = shutil.which("node") if path.suffix == ".mjs" else None
    command = [node, str(path)] if node else [sys.executable, "-I", "-B", str(path)]
    if name == "platform_probe.py":
        command.extend(["--ref", ref])
    suite = {"file": path.relative_to(ROOT).as_posix(), "results": []}
    try:
        suite["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
        if path.suffix == ".mjs" and not node:
            raise FileNotFoundError("Node.js runtime not found")
        result = subprocess.run(command, cwd=ROOT, env=env, capture_output=True, text=True, timeout=90)
        if result.returncode not in (0, 1):
            raise ValueError(f"probe exited with code {result.returncode}: {result.stderr.strip()[-1000:]}")
        rows = json.loads(result.stdout)
        if not isinstance(rows, list) or not rows:
            raise ValueError("expected a nonempty JSON array")
        ids = set()
        for row in rows:
            if not isinstance(row, dict) or not isinstance(row.get("id"), str) or not row["id"] or row["id"] in ids:
                raise ValueError("invalid or repeated observation ID")
            if row.get("status") not in STATUSES or not all(key in row for key in ("expected", "observed")):
                raise ValueError(f"invalid observation: {row['id']}")
            ids.add(row["id"])
        if not set(required).issubset(ids):
            raise ValueError(f"missing observations: {', '.join(sorted(set(required) - ids))}")
        if result.returncode == 1 and not any(row["status"] == "FAIL" for row in rows):
            raise ValueError("probe exited 1 without a failed check")
        for row in rows:
            evidence = "E2" if row["id"].startswith("L-01.") else level
            row["evidence_level"] = evidence if row["status"] in {"PASS", "FAIL"} else "E0"
            row["target_acceptance"] = "UNVERIFIED"
            row["acceptance_credit"] = 0
        suite["results"] = rows
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        suite["error"] = str(error)
        suite["results"] = [
            {"id": key, "status": "BLOCKED", "evidence_level": "E0",
             "target_acceptance": "UNVERIFIED", "acceptance_credit": 0,
             "expected": "A runnable audit observation", "observed": str(error)}
            for key in required
        ]
    return suite


def main():
    try:
        ref = revision()
    except (ValueError, subprocess.CalledProcessError) as error:
        print(error, file=sys.stderr)
        return 2
    # A process-specific workspace directory also supports sandboxed hosts with no /tmp.
    with tempfile.TemporaryDirectory(prefix="cage-audit-", dir=ROOT.parent) as temp:
        env = dict(os.environ, TMPDIR=temp, TEMP=temp, TMP=temp, AUDIT_TMPDIR=temp)
        suites = [run_suite(name, level, required, ref, env) for name, level, required in SUITES]
    try:
        if revision() != ref:
            raise ValueError("The product revision changed while the audit was running.")
    except (ValueError, subprocess.CalledProcessError) as error:
        print(error, file=sys.stderr)
        return 2
    results = [row for suite in suites for row in suite["results"]]
    ids = [row["id"] for row in results]
    if len(set(ids)) != len(ids):
        print("Duplicate observation ID across audit probes.", file=sys.stderr)
        return 2
    metadata = {
        "revision": ref,
        "scope_tree": git("rev-parse", f"{ref}:super-cage"),
        "recorded_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "host": f"{platform.system()} {platform.machine()}",
        "purpose": "component_diagnostics_only",
        "target_acceptance": "UNVERIFIED",
        "acceptance_credit": 0,
        "suites": suites,
        "diagnostic_summary": {status: sum(row["status"] == status for row in results) for status in sorted(STATUSES)},
        "target_summary": {"PASS": 0, "UNVERIFIED": len(results)},
    }
    print(json.dumps(metadata, ensure_ascii=False, indent=2))
    if any(row["status"] == "FAIL" for row in results):
        return 1
    # Even all-green local diagnostics cannot satisfy the real target gate.
    return 2


if __name__ == "__main__":
    sys.exit(main())
