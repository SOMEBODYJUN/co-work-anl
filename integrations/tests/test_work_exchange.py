import json
from pathlib import Path
import tempfile
import unittest

from integrations.workbench.cleaning import raw_interval, readable_view
from integrations.workbench.exchange import WorkExchange, WorkPending, inventory, submit


class WorkTransportTests(unittest.TestCase):
    def test_pending_is_not_silently_handled_by_native_exception_retries(self):
        with tempfile.TemporaryDirectory(dir=Path.cwd()) as temp:
            ex = WorkExchange(temp, "unit-test", "a" * 40)
            with self.assertRaises(WorkPending) as caught:
                try:
                    ex.complete("Only a transport probe; not research.", task_type="unit-test")
                except Exception:
                    self.fail("native Exception retry swallowed pending")
            pending = caught.exception
            submit(temp, pending.request_id, "test-only response", author="unit-test", model="unit-test")
            self.assertEqual(ex.complete("Only a transport probe; not research.", task_type="unit-test"), "test-only response")
            self.assertEqual(inventory(temp)["answered"], 1)
            with self.assertRaises(ValueError):
                submit(temp, pending.request_id, "overwrite forbidden", author="unit-test", model="unit-test")

    def test_content_changes_generate_a_new_request_and_tampering_is_rejected(self):
        with tempfile.TemporaryDirectory(dir=Path.cwd()) as temp:
            ex = WorkExchange(temp, "unit-test", "a" * 40)
            ids = []
            for text in ("source v1", "source v2"):
                with self.assertRaises(WorkPending) as caught:
                    ex.complete(text, task_type="unit-test")
                ids.append(caught.exception.request_id)
            self.assertNotEqual(*ids)
            path = submit(temp, ids[0], "test-only", author="unit-test", model="unit-test")
            response = json.loads(path.read_text())
            response["content"] = "corrupted"
            path.write_text(json.dumps(response))
            with self.assertRaisesRegex(ValueError, "hash mismatch"):
                ex.complete("source v1", task_type="unit-test")

    def test_readable_entities_do_not_move_source_evidence(self):
        source = '标题&#34;正文&#34;\r\n甲\t乙\u200b'
        view = readable_view(source)
        self.assertEqual(view["text"], '标题"正文"\n甲 乙')
        start = view["text"].index('"正文"')
        a, b = raw_interval(view, start, start + len('"正文"'))
        self.assertEqual(source[a:b], '&#34;正文&#34;')


if __name__ == "__main__":
    unittest.main()
