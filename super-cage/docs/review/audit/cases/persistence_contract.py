#!/usr/bin/env python3
"""Exercise production writers with an actual Linux EFBIG, without replacing I/O.

Uses only generated, nonsensitive configuration text in a temporary directory.
Exit 1 means a persistence contract failed; 2 means the check could not run.
This component probe supplies no Windows/guest integration acceptance credit.
"""

import argparse
import errno
import hashlib
import json
import os
from pathlib import Path
import platform
import runpy
import subprocess
import sys
import tempfile

AUDIT = Path(__file__).resolve().parents[1]
ROOT = AUDIT.parents[3]
PRODUCT = ROOT / "super-cage/internal/cage"
WRITERS = {
    "agent-runtime": (PRODUCT / "agent-runtime.py", "atomic_write_text"),
    "codex-account": (PRODUCT / "codex-account.py", "write_json"),
}
OLD = b'{"revision":1,"label":"previous generated configuration"}\n'
LIMIT = 4096


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def payload(writer):
    record = {"revision": 2, "label": "generated configuration " * 1024}
    return json.dumps(record, separators=(",", ":")) if writer == "agent-runtime" else record


def worker(writer, destination, failure):
    """Load the complete source module; no AST extraction or monkeypatches."""
    path, function = WRITERS[writer]
    module = runpy.run_path(str(path), run_name="audit_persistence_module")
    if failure:
        import resource
        import signal

        # A real process limit produces EFBIG. It is not disk exhaustion/ENOSPC.
        signal.signal(signal.SIGXFSZ, signal.SIG_IGN)
        resource.setrlimit(resource.RLIMIT_FSIZE, (LIMIT, LIMIT))
    try:
        module[function](destination, payload(writer))
    except OSError as error:
        print(json.dumps({"operation": "error", "errno": error.errno,
                          "error_name": errno.errorcode.get(error.errno, "UNKNOWN")}))
        return 0
    print(json.dumps({"operation": "returned"}))
    return 0


def invoke(writer, destination, failure=False):
    command = [sys.executable, "-I", "-B", str(Path(__file__).resolve()),
               "--worker", writer, "--destination", str(destination)]
    if failure:
        command.append("--file-limit")
    result = subprocess.run(command, capture_output=True, text=True, timeout=30)
    if result.returncode != 0:
        raise RuntimeError(f"writer child exited {result.returncode}: {result.stderr[-500:]}")
    return json.loads(result.stdout)


def disk_state(directory):
    return [{"name": path.name, "bytes": path.stat().st_size,
             "sha256": sha256(path.read_bytes())}
            for path in sorted(directory.iterdir()) if path.is_file()]


def main():
    results = []
    if platform.system() != "Linux":
        return {"target_acceptance": "UNVERIFIED", "status": "BLOCKED",
                "reason": "This probe requires Linux RLIMIT_FSIZE; no substitute is used."}, 2
    try:
        import resource

        if not hasattr(resource, "RLIMIT_FSIZE"):
            raise RuntimeError("RLIMIT_FSIZE unavailable")
        base = Path(os.environ.get("AUDIT_TMPDIR", ROOT.parent))
        with tempfile.TemporaryDirectory(prefix="cage-persistence-contract-", dir=base) as scratch:
            for writer, (source, function) in WRITERS.items():
                directory = Path(scratch) / writer
                directory.mkdir()
                destination = directory / "configuration.json"
                destination.write_bytes(OLD)
                baseline = invoke(writer, destination)
                normal_bytes = destination.read_bytes()
                expected_payload = payload(writer)
                expected_bytes = (expected_payload if isinstance(expected_payload, str)
                                  else json.dumps(expected_payload, separators=(",", ":"))).encode()
                normal_ok = (baseline["operation"] == "returned"
                             and normal_bytes == expected_bytes
                             and len(disk_state(directory)) == 1)
                destination.write_bytes(OLD)
                event = invoke(writer, destination, failure=True)
                failed_state = disk_state(directory)
                previous_preserved = destination.read_bytes() == OLD
                residuals = [item for item in failed_state if item["name"] != destination.name]
                recovered = invoke(writer, destination)
                recovered_bytes = destination.read_bytes()
                recovery_ok = (recovered["operation"] == "returned" and recovered_bytes == expected_bytes)
                actual_failure = event == {"operation": "error", "errno": errno.EFBIG,
                                           "error_name": "EFBIG"}
                assertions = {
                    "normal_write_and_clean_directory": normal_ok,
                    "kernel_efbig_observed": actual_failure,
                    "previous_file_preserved": previous_preserved,
                    "failed_write_temporary_files_removed": not residuals,
                    "recovery_write_matches_normal_write": recovery_ok,
                    "recovery_directory_has_only_final_file": len(disk_state(directory)) == 1,
                }
                results.append({
                    "id": "PERSIST-TEMP-01." + writer,
                    "component_status": "PASS" if all(assertions.values()) else "FAIL",
                    "target_acceptance": "UNVERIFIED",
                    "evidence_level": "E2",
                    "source": source.relative_to(ROOT).as_posix(),
                    "source_sha256": sha256(source.read_bytes()),
                    "function": function,
                    "fault": {"method": "Linux RLIMIT_FSIZE", "limit_bytes": LIMIT,
                              "not_equivalent_to": ["ENOSPC", "SIGKILL", "power loss", "Windows file lock"]},
                    "assertions": assertions,
                    "failure_result": event,
                    "old_sha256": sha256(OLD),
                    "expected_final_sha256": sha256(expected_bytes),
                    "normal_final_sha256": sha256(normal_bytes),
                    "recovery_final_sha256": sha256(recovered_bytes),
                    "failure_disk_state": failed_state,
                    "residual_count": len(residuals),
                    "residual_bytes": sum(item["bytes"] for item in residuals),
                    "recovery_disk_state": disk_state(directory),
                })
        revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
        report = {"schema": "cage.persistence-contract.v1", "revision": revision,
                  "probe_sha256": sha256(Path(__file__).read_bytes()),
                  "imported_dependency_sha256": {
                      "super-cage/internal/cage/client_runtime.py": sha256((PRODUCT / "client_runtime.py").read_bytes())},
                  "host": {"system": platform.system(), "machine": platform.machine()},
                  "scope": "Local Linux production writer functions with real filesystem I/O; no host/guest boundary exercised",
                  "target_acceptance": "UNVERIFIED", "results": results}
        return report, 1 if any(item["component_status"] == "FAIL" for item in results) else 0
    except (ImportError, OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        return {"target_acceptance": "UNVERIFIED", "status": "BLOCKED",
                "reason": str(error), "results": results}, 2


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--worker", choices=WRITERS)
    parser.add_argument("--destination", type=Path)
    parser.add_argument("--file-limit", action="store_true")
    args = parser.parse_args()
    if args.worker:
        if not args.destination:
            parser.error("--destination is required with --worker")
        sys.exit(worker(args.worker, args.destination, args.file_limit))
    report, code = main()
    print(json.dumps(report, ensure_ascii=False, indent=2))
    sys.exit(code)
