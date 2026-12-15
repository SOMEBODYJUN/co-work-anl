"""Evidence-parser tests only: generated manifests are never product evidence."""

import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

AUDIT = Path(__file__).resolve().parents[1]
ROOT = AUDIT.parents[3]


def load_tool(name):
    spec = importlib.util.spec_from_file_location(name, AUDIT / "tools" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


GATE = load_tool("boundary_gate")
SCANNER = load_tool("io_boundaries")


class BoundaryGateTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="boundary-tool-test-", dir=ROOT.parent)
        self.addCleanup(self.temporary.cleanup)
        self.directory = Path(self.temporary.name)
        self.revision = "a" * 40
        self.manifest = {
            "schema_version": 1, "run_id": "synthetic-tool-test-only",
            "product_revision": self.revision, "baseline_revision": "b" * 40,
            "cases": [],
        }
        common = {"target_os", "network_interfaces", "tcp_socket", "scratch_file_roundtrip"}
        for key, role, system, extra, os_detail in (
            ("host_preflight", "windows-host", "Windows", {"hypervisor_platform"}, {"build": 22631}),
            ("guest_preflight", "debian-guest", "Linux", {"unix_socket", "firewall_observer", "capture_devices"}, {"id": "debian", "version_id": "13"}),
        ):
            lab = {"schema_version": 1, "run_id": self.manifest["run_id"], "role": role,
                   "lab_status": "READY", "probe_sha256": "c" * 64,
                   "platform": {"system": system, "machine": "AMD64" if system == "Windows" else "x86_64"},
                   "checks": {check: {"status": "PASS"} for check in common | extra}}
            lab["checks"]["target_os"].update(os_detail)
            self.manifest[key] = self.write_artifact(f"{key}.json", lab)
        for index, case_id in enumerate(sorted(GATE.REQUIRED)):
            case = {"id": case_id, "run_id": self.manifest["run_id"], "product_revision": self.revision,
                    "status": "PASS", "evidence_level": "E5", "uses_mock": False,
                    "operator": "synthetic-operator", "reviewer": "synthetic-independent-reviewer",
                    "assertions": [{"status": "PASS", "expected": "same bytes", "observed": "same bytes"}]}
            for key in ("operation_trace", "independent_observation", "assertion_output"):
                case[key] = self.write_artifact(f"case-{index}-{key}.json", {"synthetic_unit_test_only": True, "kind": key})
            self.manifest["cases"].append(case)

    def write_artifact(self, name, value):
        data = json.dumps(value, sort_keys=True).encode()
        (self.directory / name).write_bytes(data)
        return {"path": name, "sha256": hashlib.sha256(data).hexdigest()}

    def validate(self, value=None):
        return GATE.validate(self.manifest if value is None else value, self.directory)

    def change_lab(self, key, update):
        current = json.loads((self.directory / self.manifest[key]["path"]).read_text())
        update(current)
        self.manifest[key] = self.write_artifact(self.manifest[key]["path"], current)

    def test_complete_synthetic_structure_only_is_reviewable(self):
        self.assertEqual(self.validate(), [])

    def test_missing_cases_never_pass(self):
        self.manifest["cases"] = []
        self.assertEqual(sum(error.startswith("missing case:") for error in self.validate()), 25)

    def test_duplicate_case_never_passes(self):
        self.manifest["cases"].append(copy.deepcopy(self.manifest["cases"][0]))
        self.assertTrue(any("duplicate" in error for error in self.validate()))

    def test_low_level_mock_or_unverified_never_passes(self):
        original = copy.deepcopy(self.manifest["cases"][0])
        for key, value in (("evidence_level", "E3"), ("uses_mock", True), ("status", "UNVERIFIED")):
            with self.subTest(key=key):
                self.manifest["cases"][0] = {**original, key: value}
                self.assertTrue(self.validate())

    def test_same_operator_and_reviewer_never_passes(self):
        self.manifest["cases"][0]["reviewer"] = self.manifest["cases"][0]["operator"]
        self.assertTrue(any("independent reviewer" in error for error in self.validate()))

    def test_missing_reviewer_never_passes(self):
        self.manifest["cases"][0].pop("reviewer")
        self.assertTrue(self.validate())

    def test_wrong_candidate_or_run_never_passes(self):
        case = self.manifest["cases"][0]
        case["product_revision"] = "d" * 40
        case["run_id"] = "another-run"
        self.assertTrue(any("revision differs" in error for error in self.validate()))

    def test_tampered_artifact_never_passes(self):
        artifact = self.manifest["cases"][0]["independent_observation"]
        (self.directory / artifact["path"]).write_bytes(b"modified")
        self.assertTrue(any("hash differs" in error for error in self.validate()))

    def test_empty_artifact_never_passes(self):
        case = self.manifest["cases"][0]
        path = self.directory / case["operation_trace"]["path"]
        path.write_bytes(b"")
        case["operation_trace"]["sha256"] = hashlib.sha256(b"").hexdigest()
        self.assertTrue(any("artifact is empty" in error for error in self.validate()))

    def test_shared_ui_artifact_cannot_prove_independent_outcome(self):
        case = self.manifest["cases"][0]
        case["independent_observation"] = case["operation_trace"]
        self.assertTrue(any("separate artifacts" in error for error in self.validate()))

    def test_artifact_outside_evidence_directory_never_passes(self):
        self.manifest["cases"][0]["operation_trace"]["path"] = "../unrelated-file.json"
        self.assertTrue(any("inside the evidence directory" in error for error in self.validate()))

    def test_blocked_unix_socket_preflight_never_passes(self):
        def block(lab):
            lab["checks"]["unix_socket"] = {"status": "BLOCKED", "errno": 1}
        self.change_lab("guest_preflight", block)
        self.assertTrue(any("guest_preflight" in error for error in self.validate()))

    def test_old_windows_labelled_pass_is_rejected(self):
        self.change_lab("host_preflight", lambda lab: lab["checks"]["target_os"].update(build=19045))
        self.assertTrue(self.validate())

    def test_other_linux_labelled_pass_is_rejected(self):
        self.change_lab("guest_preflight", lambda lab: lab["checks"]["target_os"].update(id="ubuntu", version_id="24.04"))
        self.assertTrue(self.validate())

    def test_wrong_architecture_labelled_ready_is_rejected(self):
        self.change_lab("host_preflight", lambda lab: lab["platform"].update(machine="ARM64"))
        self.assertTrue(self.validate())

    def test_contradictory_blocked_check_is_rejected(self):
        self.change_lab("guest_preflight", lambda lab: lab["checks"].update(extra_observer={"status": "BLOCKED"}))
        self.assertTrue(self.validate())

    def test_identity_fields_must_be_nonempty_strings(self):
        self.manifest["cases"][0]["operator"] = ["synthetic-operator"]
        self.manifest["cases"][0]["reviewer"] = ["synthetic-reviewer"]
        self.assertTrue(self.validate())

    def test_zero_is_a_valid_observed_value(self):
        self.manifest["cases"][0]["assertions"] = [{"status": "PASS", "expected": 0, "observed": 0}]
        self.assertEqual(self.validate(), [])

    def test_false_is_a_valid_observed_value(self):
        self.manifest["cases"][0]["assertions"] = [{"status": "PASS", "expected": False, "observed": False}]
        self.assertEqual(self.validate(), [])

    def test_regression_requires_baseline_red_using_same_script(self):
        case = self.manifest["cases"][0]
        case["regression_for"] = "synthetic-known-issue"
        self.assertTrue(any("red/green" in error for error in self.validate()))
        case["test_script"] = self.write_artifact("regression-script.json", {"synthetic_unit_test_only": True, "test": "same script"})
        case["test_sha256"] = case["test_script"]["sha256"]
        case["baseline_failure"] = {
            "status": "FAIL", "product_revision": self.manifest["baseline_revision"],
            "test_sha256": case["test_sha256"],
            "assertion_output": self.write_artifact("baseline-red.json", {"synthetic_unit_test_only": True, "status": "FAIL"}),
        }
        self.assertEqual(self.validate(), [])
        case["baseline_failure"]["test_sha256"] = "f" * 64
        self.assertTrue(any("same regression script" in error for error in self.validate()))

    def test_regression_script_content_must_match_declared_hash(self):
        case = self.manifest["cases"][0]
        case["regression_for"] = "synthetic-known-issue"
        case["test_script"] = self.write_artifact("regression-script.json", {"synthetic_unit_test_only": True})
        case["test_sha256"] = "e" * 64
        case["baseline_failure"] = {
            "status": "FAIL", "product_revision": self.manifest["baseline_revision"],
            "test_sha256": case["test_sha256"],
            "assertion_output": self.write_artifact("baseline-red.json", {"synthetic_unit_test_only": True}),
        }
        self.assertTrue(any("does not match" in error for error in self.validate()))

    def test_structurally_ready_cli_never_approves_product_release(self):
        manifest = self.directory / "synthetic-manifest.json"
        manifest.write_text(json.dumps(self.manifest))
        result = subprocess.run([sys.executable, "-I", "-B", str(AUDIT / "tools/boundary_gate.py"), str(manifest)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["status"], "EVIDENCE_READY_FOR_REVIEW")
        self.assertIs(report["product_release_approved"], False)


class BoundaryScannerTests(unittest.TestCase):
    def test_python_ast_identifies_owner_without_string_or_comment_calls(self):
        source = '''def save(path):
    text = "os.remove(path)"
    # os.remove(path)
    path.write_text(text)
'''
        functions, calls, limitations = SCANNER.scan("generated_parser_test.py", source)
        self.assertEqual([(call["callee"], call["owner"], call["line"]) for call in calls], [("path.write_text", "save", 4)])
        self.assertEqual(functions[0]["extractor"], "python_ast")
        self.assertEqual(limitations, [])

    def test_go_lexical_candidates_remain_explicitly_limited(self):
        source = '''package example
func save() {
    // os.Remove(path)
    text := "os.Remove(path)"
    os.WriteFile(path, []byte(text), 0600)
}
'''
        functions, calls, limitations = SCANNER.scan("generated_parser_test.go", source)
        self.assertEqual([call["callee"] for call in calls], ["os.WriteFile"])
        self.assertEqual(calls[0]["owner"], "save")
        self.assertEqual(functions[0]["extractor"], "lexical_candidate")
        self.assertTrue(limitations)


if __name__ == "__main__":
    unittest.main()
