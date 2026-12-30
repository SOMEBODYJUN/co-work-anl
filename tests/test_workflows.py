"""Exact text, amendment, requirement and evidence coverage tests."""
import importlib.util
import io
import json
from pp_test_paths import private_temp
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/workflows.py"
SPEC = importlib.util.spec_from_file_location("pp_workflows", SCRIPT)
wf = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(wf)


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        temp = private_temp()
        self.addCleanup(temp.cleanup)
        self.file = Path(temp.name).resolve() / "本地记录.json"
        self.original = "  整理文件。\n仅预览，不删除！  "
        self.call("init", "--text", self.original, "--title", "文件整理")

    def call(self, *argv, code=0):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            self.assertEqual(wf.main(["--file", str(self.file), *argv]), code)
        return json.loads(err.getvalue() if code == 2 else out.getvalue())

    def req(self, quote="不", message="M1", *extra, code=0):
        return self.call("requirement", "--message", message, "--quote", quote,
                         "--meaning", "保留短词与标点", *extra, code=code)

    def record(self, status="passed", step="S1", *extra, code=0):
        return self.call("record", "--step", step, "--status", status,
                         "--evidence", "本机演练结果", *extra, code=code)

    def test_exact_quote_and_unchanged_on_error(self):
        before = self.file.read_bytes()
        self.assertEqual(json.loads(before)["messages"][0]["text"], self.original)
        self.req("不 删除", code=2)
        self.req("不", "M2", code=2)
        self.call("init", "--title", "重建", "--text", "覆盖", code=2)
        self.assertEqual(before, self.file.read_bytes())
        self.assertEqual(self.req()["id"], "R1")
        self.assertEqual(self.call("verify", code=1)["unresolved"][0]["status"], "no-step")


    def test_multiple_steps_partial_evidence_and_pending_local(self):
        self.req()
        self.req("仅预览")
        self.call("step", "--title", "扫描", "--requires", "R1", "R2")
        self.call("step", "--title", "清单", "--requires", "R2")
        self.record("passed", "S1", "--requires", "R1")
        self.record("passed", "S2")
        self.assertFalse(self.call("verify", code=1)["complete"])
        for status in ("failed", "blocked", "pending-local"):
            self.record(status, "S1", "--requires", "R2")
            report = self.call("verify", code=1)
            self.assertEqual(report["unresolved"][0]["status"], status)
        self.record("passed", "S1", "--requires", "R2")
        self.assertTrue(self.call("verify")["complete"])
        self.record("failed", "S2")
        self.assertFalse(self.call("verify", code=1)["complete"])

    def test_amendment_keeps_history_and_requires_new_evidence(self):
        self.req()
        self.call("step", "--title", "扫描", "--requires", "R1")
        self.record()
        self.assertTrue(self.call("verify")["complete"])
        self.call("amend", "--text", "还有，保持文件名")
        report = self.call("verify", code=1)
        self.assertEqual(report["unmapped_messages"], ["M2"])
        self.assertEqual(report["unresolved"][0]["status"], "needs-review")
        self.req("保持文件名", "M2")
        self.call("step", "--title", "核对", "--requires", "R2")
        self.record("passed", "S2")
        self.assertFalse(self.call("verify", code=1)["complete"])
        self.record()
        self.assertEqual(self.call("verify")["version"], "M2")
        data = json.loads(self.file.read_bytes())
        self.assertEqual(len(data["records"]), 3)
        self.assertEqual(data["records"][0]["version"], "M1")


    def test_explicit_replacement_and_foreign_step(self):
        self.req()
        self.call("step", "--title", "扫描", "--requires", "R1")
        self.record("pending-local")
        self.call("amend", "--text", "改为复制")
        self.req("复制", "M2", "--supersedes", "R1")
        self.req("复制", "M2", "--supersedes", "R1", code=2)
        self.record("passed", "S1", "--requires", "R1", code=2)
        self.record("passed", "S1", "--requires", "R2", code=2)
        self.call("step", "--title", "复制", "--requires", "R2")
        self.record("passed", "S2")
        self.assertEqual(self.call("verify")["active"], ["R2"])

    def test_bad_ledger_cannot_verify_as_complete(self):
        self.assertFalse(self.call("verify", code=1)["complete"])
        self.req()
        self.call("step", "--title", "测试", "--requires", "R1")
        self.record()
        data = json.loads(self.file.read_bytes())
        data["records"][0]["evidence"] = " "
        self.file.write_text(json.dumps(data), encoding="utf-8")
        self.call("verify", code=2)

    def test_one_word_correction_cannot_be_overruled_by_an_older_quote(self):
        self.req("删除")
        self.call("step", "--title", "演练", "--requires", "R1")
        self.record()
        self.assertTrue(self.call("verify")["complete"])
        self.call("amend", "--text", "不")
        pending = self.call("verify", code=1)
        self.assertEqual(pending["unmapped_messages"], ["M2"])
        self.assertEqual(pending["unresolved"][0]["status"], "needs-review")
        self.req("不", "M2", "--supersedes", "R1")
        before = self.file.read_bytes()
        self.req("删除", "M1", "--supersedes", "R2", code=2)
        self.assertEqual(self.file.read_bytes(), before)
        self.assertFalse(self.call("verify", code=1)["complete"])


if __name__ == "__main__":
    unittest.main()
