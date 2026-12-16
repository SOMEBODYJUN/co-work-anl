"""Verify explicit cross-checks through the public clients and local provider fixtures."""

import asyncio
from contextlib import redirect_stdout
from importlib.resources import files
from importlib.util import find_spec
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
import unittest
from unittest.mock import patch

from shop_search.cli import main
from shop_search.http_api import build_http_server
from shop_search.model_client import JsonClient, ResearchTools, TOOL_DEFINITIONS
from shop_search.providers import ROUTE_NAMES, RoutedProvider, SearxngProvider
from shop_search.service import load, resume, search
from test_providers import response, searxng_server


PRIMARY = "searxng"
SECONDARY = "searxng_secondary"
QUERY = "市场博弈 本科课程"
CHECK = {"query": QUERY, "axis": "课程", "purpose": "核实先修条件", "provider": SECONDARY}
FIRST = response([{"url": "https://merchant.test/course"}])
SECOND = response([{"url": "https://university.test/syllabus"}])


def routes(first, second):
    return RoutedProvider([SearxngProvider(first), SearxngProvider(second, name=SECONDARY)])


class QueryRouteTests(unittest.TestCase):
    def setUp(self):
        work = TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.directory = Path(work.name)
        self.report = search({"need": "fixture"}, state_dir=self.directory)
        self.run_id = self.report["run_id"]

    def test_model_tool_through_http_can_challenge_first_nonempty_result(self):
        schema = next(tool["function"]["parameters"] for tool in TOOL_DEFINITIONS
                      if tool["function"]["name"] == "search_queries")
        query = schema["properties"]["queries"]["items"]["anyOf"][1]
        self.assertEqual(query["properties"]["provider"]["enum"], list(ROUTE_NAMES))
        with (searxng_server(FIRST) as (first, calls1), searxng_server(SECOND) as (second, calls2),
              build_http_server(host="127.0.0.1", port=0, state_dir=self.directory,
                                provider=routes(first, second), token=None) as server):
            thread = Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True)
            thread.start()
            try:
                url = f"http://127.0.0.1:{server.server_port}"
                backend = JsonClient(url, None, "fixture", 5, backend=True)
                tools = ResearchTools(backend, self.run_id, "fixture", self.report)
                status = tools.dispatch("get_search_status", {})
                self.assertEqual(status["routes"], [PRIMARY, SECONDARY])
                auto = tools.dispatch("search_queries", {"queries": [QUERY]})
                self.assertEqual((len(calls1), len(calls2)), (1, 0))
                self.assertEqual(auto["queries"][0]["result_provider"], PRIMARY)
                check = tools.dispatch("search_queries", {"queries": [CHECK]})
                self.assertEqual((len(calls1), len(calls2)), (1, 1))
                self.assertEqual(check["leads"][0]["url"], "https://university.test/syllabus")
                self.assertEqual(check["leads"][0]["provider"], SECONDARY)
                event = check["queries"][0]
                self.assertEqual(event["requested_provider"], SECONDARY)
                self.assertEqual(event["result_provider"], SECONDARY)
                self.assertEqual([item["provider"] for item in event["attempts"]], [SECONDARY])
                self.assertEqual(check["budget_used"]["http_requests"], 2)
                self.assertEqual(check["budget_used"]["queries"], 2)
                self.assertIsNone(check["decision"])
            finally:
                server.shutdown()
                thread.join()

    def test_cli_preserves_disabled_selection_without_enabling_configured_endpoint(self):
        def call(*args):
            output = StringIO()
            with redirect_stdout(output):
                self.assertEqual(main(["--state-dir", str(self.directory), "resume", self.run_id,
                                       "--provider", "auto", *args]), 0)
            return json.loads(output.getvalue())

        path = self.directory / "queries.json"
        path.write_text(json.dumps([CHECK, QUERY]), encoding="utf-8")
        with (searxng_server(FIRST) as (first, calls1), searxng_server(SECOND) as (second, calls2),
              patch.dict("os.environ", {"SHOP_SEARCH_SEARXNG_URL": first, "SHOP_SEARCH_ROUTE": PRIMARY,
                                        "SHOP_SEARCH_SEARXNG_SECONDARY_URL": second}, clear=True)):
            paused = call("--queries", str(path))
            self.assertEqual(paused["stop_reason"], "provider_unconfigured")
            self.assertEqual(paused["pending_queries"], [CHECK])
            self.assertEqual(paused["budget_used"]["queries"], 1)
            self.assertEqual((len(calls1), len(calls2)), (1, 0))
            with patch.dict("os.environ", {"SHOP_SEARCH_ROUTE": f"{PRIMARY},{SECONDARY}"}):
                done = call()
            self.assertEqual(done["pending_queries"], [])
            self.assertEqual([e["result_provider"] for e in done["queries"]], [PRIMARY, SECONDARY])
            self.assertEqual((len(calls1), len(calls2)), (1, 1))

    def test_cooldown_keeps_selected_route_without_blocking_another_route(self):
        limited = (429, {"Retry-After": "90"}, b"")
        with searxng_server(FIRST) as (first, calls1), searxng_server(limited, SECOND) as (second, calls2):
            provider = routes(first, second)
            report = resume(self.run_id, state_dir=self.directory, provider=provider,
                            queries=[CHECK, {"query": QUERY, "provider": PRIMARY}])
            self.assertEqual([e["status"] for e in report["queries"]], ["deferred", "results"])
            self.assertEqual(report["stop_reason"], "provider_cooldown")
            self.assertEqual(report["pending_queries"], [CHECK])
            self.assertEqual(report["budget_used"]["queries"], 1)
            self.assertEqual(report["budget_used"]["http_requests"], 2)
            self.assertEqual((len(calls1), len(calls2)), (1, 1))
            with patch("shop_search.providers.time.time", return_value=report["retry_at"] + 1):
                done = resume(self.run_id, state_dir=self.directory, provider=provider)
            self.assertEqual(done["pending_queries"], [])
            self.assertNotIn("retry_at", done)
            self.assertEqual((len(calls1), len(calls2)), (1, 2))
            self.assertEqual(done["budget_used"]["http_requests"], 3)

    def test_empty_selected_route_never_falls_back_and_batch_retains_pin(self):
        with searxng_server(FIRST) as (first, calls1), searxng_server(response([])) as (second, calls2):
            provider = routes(first, second)
            paused = resume(self.run_id, state_dir=self.directory, provider=provider,
                            queries=["different query", CHECK], batch_limit=1)
            self.assertEqual(paused["stop_reason"], "batch_limit")
            self.assertEqual(paused["pending_queries"], [CHECK])
            done = resume(self.run_id, state_dir=self.directory, provider=provider)
            self.assertEqual(done["queries"][-1]["status"], "empty")
            self.assertEqual((len(calls1), len(calls2)), (1, 1))
            self.assertEqual(done["queries"][-1]["purpose"], CHECK["purpose"])

    def test_access_denial_skips_only_the_failed_route_and_never_retries_the_query(self):
        with searxng_server(FIRST) as (first, calls1), searxng_server((403, {}, b"")) as (second, calls2):
            provider = routes(first, second)
            later = {**CHECK, "query": "same route later"}
            report = resume(self.run_id, state_dir=self.directory, provider=provider,
                            queries=[CHECK, later, {"query": "another topic", "provider": PRIMARY}])
            self.assertEqual(report["stop_reason"], "provider_unavailable")
            self.assertEqual(report["pending_queries"], [later])
            self.assertEqual([e["status"] for e in report["queries"]], ["error", "results"])
            self.assertEqual((len(calls1), len(calls2)), (1, 1))
            self.assertEqual(calls1[0][1]["q"], ["another topic"])

    def test_unknown_selection_is_rejected_before_queue_mutation(self):
        schema = json.loads(files("shop_search").joinpath("data/schemas/report.json").read_text("utf-8"))
        query = schema["properties"]["pending_queries"]["items"]["oneOf"][1]
        self.assertEqual(query["properties"]["provider"]["enum"], list(ROUTE_NAMES))
        for invalid in ("auto", "offline", "https://unconfigured.test", None, [PRIMARY]):
            with self.subTest(invalid=invalid), self.assertRaisesRegex(ValueError, "query.provider"):
                resume(self.run_id, state_dir=self.directory, queries=[QUERY, {**CHECK, "provider": invalid}])
        self.assertEqual(load(self.run_id, state_dir=self.directory), self.report)

    @unittest.skipUnless(find_spec("mcp"), "MCP integration requires the optional [mcp] dependency")
    def test_mcp_accepts_query_selection(self):
        from mcp.shared.memory import create_connected_server_and_client_session
        from shop_search.mcp_server import build_server

        async def exercise(provider):
            server = build_server(self.directory, provider=provider)
            async with create_connected_server_and_client_session(server) as client:
                result = await client.call_tool("resume_research", {"run_id": self.run_id, "queries": [CHECK]})
                self.assertFalse(result.isError, result.content)
                self.assertEqual(result.structuredContent["queries"][0]["result_provider"], SECONDARY)

        with searxng_server(FIRST) as (first, calls1), searxng_server(SECOND) as (second, calls2):
            asyncio.run(exercise(routes(first, second)))
            self.assertEqual((len(calls1), len(calls2)), (0, 1))
