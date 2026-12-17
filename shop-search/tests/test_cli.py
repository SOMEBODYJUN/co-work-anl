"""Exercise the public CLI boundary, including an AI-authored research round."""

import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Thread
import unittest
from urllib.parse import urljoin
from urllib.request import ProxyHandler, Request, build_opener

from shop_search.http_api import build_http_server


class CLITests(unittest.TestCase):
    def test_http_example_drains_one_batch_without_resubmitting_queries(self):
        class SearchFixture:
            name = "fixture"

            def __init__(self):
                self.queries = []

            def search(self, query, *, market, limit):
                self.queries.append(query)
                return []

        script = Path(__file__).resolve().parents[1] / "deployment" / "http_client.py"
        queries = [f"query {index}" for index in range(5)]
        query_args = [arg for query in queries for arg in ("--query", query)]
        provider = SearchFixture()
        with TemporaryDirectory() as temporary, build_http_server(
            host="127.0.0.1", port=0, state_dir=Path(temporary), provider=provider, token="test-token",
        ) as server:
            thread = Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True)
            thread.start()
            try:
                endpoint = f"http://127.0.0.1:{server.server_port}"
                schema_url = endpoint + "/v1/schemas/report"
                opener = build_opener(ProxyHandler({}))

                def get_schema(url):
                    request = Request(url, headers={"Authorization": "Bearer test-token"})
                    with opener.open(request, timeout=5) as response:
                        return json.load(response)

                request_ref = get_schema(schema_url)["properties"]["request"]["$ref"]
                self.assertEqual(get_schema(urljoin(schema_url, request_ref)),
                                 get_schema(endpoint + "/v1/schemas/request"))
                result = subprocess.run(
                    [sys.executable, str(script), "--endpoint", endpoint,
                     "cup cleaning tablets", *query_args],
                    env={**os.environ, "SHOP_SEARCH_API_TOKEN": "test-token"},
                    capture_output=True, text=True, timeout=10,
                )
            finally:
                server.shutdown()
                thread.join()
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(provider.queries, queries)
        self.assertEqual([event["query"] for event in report["queries"]], queries)
        self.assertEqual(report["pending_queries"], [])
        self.assertEqual(report["stop_reason"], "awaiting_agent")

    def test_create_record_assessment_reopen_and_invalidate(self):
        project = Path(__file__).resolve().parents[1]
        env = {**os.environ, "PYTHONPATH": str(project / "src")}
        with TemporaryDirectory() as temporary:
            state = Path(temporary) / "runs"

            def call(*args):
                return subprocess.run(
                    [sys.executable, "-m", "shop_search", "--state-dir", str(state), *args],
                    env=env, cwd=temporary, capture_output=True, text=True,
                )

            created = call("search", "不装电池的有线鼠标")
            self.assertEqual(created.returncode, 0, created.stderr)
            first = json.loads(created.stdout)
            self.assertIsNone(first["decision"])
            self.assertEqual(first["queries"], [])
            self.assertNotIn("risk", first["request"])
            run_id = first["run_id"]
            records = [
                {"id": "source", "kind": "source", "author": "test-agent", "content": {
                    "url": "https://example.test/manual", "text": "Synthetic source only; not purchase evidence."
                }, "references": []},
                {"id": "model", "kind": "candidate", "author": "test-agent", "content": {
                    "model": "Synthetic model", "variant": "Wired"
                }, "references": ["source"]},
                {"id": "round-review", "kind": "review", "author": "test-agent", "content": {
                    "round": "Identity check", "finding": "The manual describes a wired model.",
                    "decision_effect": "Keep the wired model in the comparison.",
                    "next_search": "Look up seller_SKU #1 and its delivered price."
                }, "references": ["source", "model"]},
                {"id": "assessment", "kind": "assessment", "author": "test-agent", "content": {
                    "status": "options", "summary": "Synthetic AI conclusion preserved verbatim.",
                    "recommended": ["model"], "uncertainty": "Synthetic record; not a real recommendation."
                }, "references": ["model", "source"]},
            ]
            batch = Path(temporary) / "round.json"
            batch.write_text(json.dumps(records), encoding="utf-8")
            resumed = call("resume", run_id, "--entries", str(batch))
            self.assertEqual(resumed.returncode, 0, resumed.stderr)
            report = json.loads(resumed.stdout)
            self.assertEqual(report["decision"]["author"], "test-agent")
            self.assertEqual(report["decision"]["summary"], records[-1]["content"]["summary"])
            reopened = call("report", run_id, "--format", "json")
            self.assertEqual(json.loads(reopened.stdout), report)
            rendered = call("report", run_id, "--format", "markdown")
            self.assertEqual(rendered.returncode, 0, rendered.stderr)
            self.assertIn("test-agent", rendered.stdout)
            self.assertIn("Synthetic AI conclusion preserved verbatim.", rendered.stdout)
            self.assertIn("### Identity check", rendered.stdout)
            self.assertIn("Look up seller&#95;SKU &#35;1 and its delivered price.", rendered.stdout)
            self.assertIn("关联回执　source、model", rendered.stdout)
            batch.write_text(json.dumps([{
                "id": "later", "kind": "source", "author": "test-agent",
                "content": {"text": "New source for AI reassessment."}, "references": []
            }]), encoding="utf-8")
            invalidated = call("resume", run_id, "--entries", str(batch))
            self.assertEqual(invalidated.returncode, 0, invalidated.stderr)
            self.assertIsNone(json.loads(invalidated.stdout)["decision"])
            self.assertFalse(json.loads(invalidated.stdout)["assessment_current"])
            invalidated_markdown = call("report", run_id, "--format", "markdown")
            self.assertNotIn("Synthetic AI conclusion preserved verbatim.", invalidated_markdown.stdout)
            audited = call("audit", run_id)
            self.assertEqual(audited.returncode, 0, audited.stderr)
            self.assertIn("Structural", json.loads(audited.stdout)["limitation"])

    def test_old_semantic_payload_fails_with_actionable_message(self):
        project = Path(__file__).resolve().parents[1]
        with TemporaryDirectory() as temporary:
            request = Path(temporary) / "request.json"
            request.write_text(json.dumps({"need": "鼠标", "risk": "high"}), encoding="utf-8")
            result = subprocess.run(
                [sys.executable, "-m", "shop_search", "--state-dir", str(Path(temporary) / "runs"),
                 "search", "--request", str(request)],
                env={**os.environ, "PYTHONPATH": str(project / "src")},
                cwd=temporary, capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 2)
            self.assertIn("risk", result.stderr)
