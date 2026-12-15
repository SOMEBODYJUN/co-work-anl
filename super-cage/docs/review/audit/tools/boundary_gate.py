"""Fail closed unless the minimum real boundary evidence matrix is complete.

This validates evidence bookkeeping and artifact integrity, not the truth of an
operator's claims. Independent review and the full RELEASE-GATE remain required.
"""

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

CONTRACTS = ("file-publication", "network-revocation", "process-tree-stop", "session-ownership", "ipc-backpressure")
PHASES = ("normal", "before-execution", "in-flight", "committed-no-receipt", "recovery")
REQUIRED = {f"{contract}/{phase}" for contract in CONTRACTS for phase in PHASES}


def validate(manifest, root):
    errors = []
    if not isinstance(manifest, dict):
        return ["manifest must be an object"]
    root = root.resolve(strict=True)

    def nonempty_string(value):
        return isinstance(value, str) and bool(value.strip())

    def artifact(item):
        if not isinstance(item, dict) or not isinstance(item.get("path"), str) or not re.fullmatch(r"[0-9a-f]{64}", str(item.get("sha256", ""))):
            raise ValueError("artifact needs a relative path and SHA-256")
        raw = Path(item["path"])
        if raw.is_absolute() or ".." in raw.parts:
            raise ValueError("artifact must stay inside the evidence directory")
        path = (root / raw).resolve(strict=True)
        if not path.is_relative_to(root) or not path.is_file():
            raise ValueError("artifact escaped evidence directory or is not a file")
        if not path.stat().st_size:
            raise ValueError(f"artifact is empty: {raw}")
        if hashlib.sha256(path.read_bytes()).hexdigest() != item["sha256"]:
            raise ValueError(f"artifact hash differs: {raw}")
        return path

    def load_lab(key, role):
        try:
            path = artifact(manifest.get(key))
            lab = json.loads(path.read_text())
            expected = {"target_os", "network_interfaces", "tcp_socket", "scratch_file_roundtrip"}
            expected |= {"unix_socket", "firewall_observer", "capture_devices"} if role == "debian-guest" else {"hypervisor_platform"}
            checks = lab.get("checks", {})
            if (lab.get("schema_version") != 1 or not re.fullmatch(r"[0-9a-f]{64}", str(lab.get("probe_sha256", "")))
                    or lab.get("role") != role or lab.get("lab_status") != "READY" or not nonempty_string(lab.get("run_id"))
                    or lab.get("run_id") != manifest.get("run_id") or not expected.issubset(checks)
                    or any(not isinstance(check, dict) or check.get("status") != "PASS" for check in checks.values())):
                raise ValueError(f"{role} capabilities missing, blocked or from another run")
            system = "Windows" if role == "windows-host" else "Linux"
            if lab.get("platform", {}).get("system") != system or lab.get("platform", {}).get("machine", "").lower() not in {"amd64", "x86_64"}:
                raise ValueError(f"{role} platform mismatch")
            target = checks["target_os"]
            if role == "windows-host":
                if type(target.get("build")) is not int or target["build"] < 22000:
                    raise ValueError("Windows 11 build required")
            elif target.get("id") != "debian" or target.get("version_id") != "13":
                raise ValueError("Debian 13 required")
        except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
            errors.append(f"{key}: {error}")

    if manifest.get("schema_version") != 1:
        errors.append("unsupported or missing schema_version")
    if not nonempty_string(manifest.get("run_id")):
        errors.append("nonempty string run_id required")
    for key in ("product_revision", "baseline_revision"):
        if not re.fullmatch(r"[0-9a-f]{40}", str(manifest.get(key, ""))):
            errors.append(f"missing full {key}")
    load_lab("host_preflight", "windows-host")
    load_lab("guest_preflight", "debian-guest")
    cases = manifest.get("cases", [])
    if not isinstance(cases, list):
        return errors + ["cases must be an array"]
    seen = set()
    for case in cases:
        if not isinstance(case, dict):
            errors.append("case must be an object")
            continue
        case_id = case.get("id")
        if not isinstance(case_id, str) or case_id not in REQUIRED or case_id in seen:
            errors.append(f"unknown or duplicate case ID: {case_id}")
            continue
        seen.add(case_id)
        problems = []
        if case.get("status") != "PASS" or case.get("evidence_level") != "E5" or case.get("uses_mock") is not False:
            problems.append("requires PASS, E5 and uses_mock=false")
        if case.get("run_id") != manifest.get("run_id") or case.get("product_revision") != manifest.get("product_revision"):
            problems.append("run or candidate revision differs")
        if not nonempty_string(case.get("operator")) or not nonempty_string(case.get("reviewer")) or case.get("operator") == case.get("reviewer"):
            problems.append("independent reviewer required")
        # Different observers must provide operation and outcome records. A UI
        # success response alone is never enough, even if relabelled E5.
        artifacts = []
        for key in ("operation_trace", "independent_observation", "assertion_output"):
            try:
                artifacts.append(artifact(case.get(key)))
            except (OSError, ValueError, TypeError) as error:
                problems.append(f"{key}: {error}")
        if len(set(artifacts)) != len(artifacts):
            problems.append("operation, observation and assertion must be separate artifacts")
        if not isinstance(case.get("assertions"), list) or not case["assertions"] or any(not isinstance(a, dict) or a.get("status") != "PASS" or "expected" not in a or "observed" not in a or a["expected"] is None or a["observed"] is None for a in case.get("assertions", [])):
            problems.append("explicit expected/observed passing assertions required")
        if case.get("regression_for"):
            try:
                red = case["baseline_failure"]
                if red.get("status") != "FAIL" or red.get("product_revision") != manifest.get("baseline_revision"):
                    raise ValueError("baseline must fail at recorded baseline revision")
                artifact(red.get("assertion_output"))
                script = case.get("test_script")
                artifact(script)
                if script["sha256"] != case.get("test_sha256"):
                    raise ValueError("regression script artifact does not match test_sha256")
                if not re.fullmatch(r"[0-9a-f]{64}", str(case.get("test_sha256", ""))) or red.get("test_sha256") != case.get("test_sha256"):
                    raise ValueError("baseline and candidate must use the same regression script hash")
            except (KeyError, OSError, ValueError, TypeError, AttributeError) as error:
                problems.append(f"red/green regression: {error}")
        if problems:
            errors.append(f"{case_id}: " + "; ".join(problems))
    errors.extend(f"missing case: {case_id}" for case_id in sorted(REQUIRED - seen))
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    try:
        errors = validate(json.loads(args.manifest.read_text()), args.manifest.parent)
    except (OSError, ValueError) as error:
        errors = [str(error)]
    print(json.dumps({"status": "BLOCKED" if errors else "EVIDENCE_READY_FOR_REVIEW",
                      "required_cases": len(REQUIRED), "errors": errors,
                      "product_release_approved": False}, ensure_ascii=False, indent=2))
    return 2 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
