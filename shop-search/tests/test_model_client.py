"""Test the model driver against explicit HTTP contract fixtures."""

from contextlib import contextmanager, redirect_stderr, redirect_stdout
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from io import StringIO
import json
import os
from threading import Thread
import unittest
from unittest.mock import patch

from shop_search.model_client import ClientError, JsonClient, main


RUN_ID = "1" * 32
SOURCE_URL = "https://example.test/cup-tablet"
RUN_PATH = f"/v1/runs/{RUN_ID}"


@contextmanager
def json_service(route):
    class Handler(BaseHTTPRequestHandler):
        def _handle(self):
            length = int(self.headers.get("Content-Length", "0"))
            body = json.loads(self.rfile.read(length)) if length else None
            status, headers, result = route(self.path, body, self.headers)
            data = json.dumps(result, ensure_ascii=False).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            for header, value in headers.items():
                self.send_header(header, value)
            self.end_headers()
            self.wfile.write(data)

        do_GET = _handle
        do_POST = _handle

        def log_message(self, *args):
            pass

    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
        worker = Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True)
        worker.start()
        try:
            yield f"http://127.0.0.1:{server.server_port}"
        finally:
            server.shutdown()
            worker.join()


class ShopFixture:
    def __init__(self):
        self.report = {"run_id": RUN_ID, "assessment_current": False, "decision": None, "entries": [],
                       "queries": [], "leads": []}
        self.requests = []

    def route(self, path, body, headers):
        self.requests.append((path, body, headers.get("Authorization")))
        if path == "/v1/workflow":
            result = {"workflow": "先实际搜索并读取，再提交结论。"}
        elif path == "/v1/search/status":
            result = {"provider": "fixture_search", "configured": True}
        elif path == "/v1/runs":
            self.report["request"] = body["request"]
            result = self.report
        elif path == RUN_PATH:
            result = self.report
        elif path == RUN_PATH + "/read":
            item = {"run_id": RUN_ID, "source_id": "s1", "status": "read", "url": body["url"],
                    "text": "Fixture original document. " * 800}
            self.report["entries"].append({"id": "s1", "kind": "source", "content": {"url": body["url"]}})
            result = item
        elif path == RUN_PATH + "/resume":
            if "queries" in body:
                self.report["queries"].append({"id": "q1", "status": "results", "http_requests": 1})
                self.report["leads"].append({"id": "l1", "query_id": "q1", "url": SOURCE_URL})
            for entry in body.get("entries", []):
                self.report["entries"].append(entry)
                if entry["kind"] == "assessment":
                    self.report["decision"] = {**entry["content"], "author": entry["author"], "entry_id": entry["id"]}
                    self.report["assessment_current"] = True
            result = self.report
        else:
            return 404, {}, {"error": "unknown fixture endpoint"}
        return 200, {}, result


def chat_call(name, args, call_id):
    return {"choices": [{"message": {"role": "assistant", "content": None, "tool_calls": [{
        "type": "function", "id": call_id, "function": {"name": name, "arguments": json.dumps(args)}
    }]}}]}


def invoke(args, env=None):
    stdout, stderr = StringIO(), StringIO()
    with patch.dict(os.environ, env or {}, clear=True), redirect_stdout(stdout), redirect_stderr(stderr):
        code = main(args)
    return code, stdout.getvalue(), stderr.getvalue()


class ModelClientTests(unittest.TestCase):
    def test_real_http_loop_executes_only_shop_tools_and_persists_assessment(self):
        shop = ShopFixture()
        model_requests = []
        calls = [
            chat_call("search_queries", {"queries": [{"query": "杯清洁片 标签", "axis": "market"}]}, "t1"),
            chat_call("read_research_source", {"url": SOURCE_URL}, "t2"),
            chat_call("save_research_entries", {"entries": [
                {"id": "c1", "kind": "candidate", "content": {"name": "Fixture only"}, "references": ["s1"]},
                {"id": "a1", "kind": "assessment", "content": {"status": "options", "summary": "Fixture result",
                                                             "recommended": ["c1"]}, "references": ["s1", "c1"]},
            ]}, "t3"),
            {"choices": [{"message": {"role": "assistant", "content": "Fixture response."}}]},
        ]

        def model_route(path, body, headers):
            model_requests.append((path, body, headers.get("Authorization")))
            return 200, {}, calls[len(model_requests) - 1]

        with json_service(shop.route) as shop_url, json_service(model_route) as model_url:
            code, out, err = invoke(
                ["--shop-url", shop_url, "--model-base-url", model_url + "/v1", "--model", "demo",
                 "start", "要找清洁泡腾片", "--max-queries", "7"],
                {"SHOP_SEARCH_MODEL_API_KEY": "model-secret", "SHOP_SEARCH_API_TOKEN": "shop-secret"},
            )
        self.assertEqual(code, 0, err)
        result = json.loads(out)
        self.assertEqual(result["driver_status"], "assessment_saved")
        self.assertEqual(result["decision"]["author"], "model:demo")
        self.assertEqual(result["decision"]["summary"], "Fixture result")
        self.assertEqual((result["model_requests"], result["tool_calls"]), (4, 3))
        self.assertNotIn("secret", out + err)
        self.assertEqual(shop.report["request"]["budget"], {"max_queries": 7})
        self.assertEqual([request[2] for request in shop.requests], ["Bearer shop-secret"] * len(shop.requests))
        for path, request, auth in model_requests:
            self.assertEqual((path, auth), ("/v1/chat/completions", "Bearer model-secret"))
            self.assertTrue(all(tool["type"] == "function" for tool in request["tools"]))
            self.assertNotIn("web_search", json.dumps(request["tools"]))
            self.assertNotIn("shop-secret", json.dumps(request))
        self.assertIn("先实际搜索", model_requests[0][1]["messages"][0]["content"])
        tool_responses = [
            message for message in model_requests[-1][1]["messages"] if message["role"] == "tool"
        ]
        self.assertEqual([message["tool_call_id"] for message in tool_responses], ["t1", "t2", "t3"])
        read_result = json.loads(tool_responses[1]["content"])
        self.assertEqual(read_result["source_id"], "s1")
        self.assertEqual(len(read_result["text"]), 16_000)
        self.assertTrue(read_result["truncated_for_model"])

    def test_stops_at_tool_cap_without_executing_unrecognized_tools(self):
        shop = ShopFixture()
        model_requests = []

        def model_route(path, body, headers):
            model_requests.append(body)
            return 200, {}, chat_call("buy_product", {"url": SOURCE_URL}, "untrusted")

        with json_service(shop.route) as shop_url, json_service(model_route) as model_url:
            code, out, err = invoke(
                ["--shop-url", shop_url, "--model-base-url", model_url, "--model", "demo",
                 "--max-tool-calls", "2", "start", "cup"],
            )
        self.assertEqual(code, 0, err)
        self.assertEqual(json.loads(out)["driver_status"], "model_tool_budget")
        self.assertIn("Call a listed Shop Search tool", model_requests[1]["messages"][-1]["content"])
        self.assertFalse(any(path.endswith(("/read", "/resume")) for path, *_ in shop.requests))

    def test_failed_model_request_saves_run_id_and_shields_error_detail(self):
        shop = ShopFixture()

        def model_route(path, body, headers):
            return 401, {}, {"error": "Do not display this body or fake-key"}

        with json_service(shop.route) as shop_url, json_service(model_route) as model_url:
            code, out, err = invoke(["--shop-url", shop_url, "--model-base-url", model_url,
                                     "--model", "demo", "start", "cup"])
        self.assertEqual(code, 2)
        self.assertEqual(out, "")
        self.assertIn("HTTP 401", err)
        self.assertIn(f"resume {RUN_ID}", err)
        self.assertNotIn("fake-key", err)

    def test_connections_preserve_auth_on_same_host_only(self):
        with self.assertRaisesRegex(ClientError, "requires HTTPS"):
            JsonClient("http://example.test", "secret", "Remote", 5)
        with self.assertRaisesRegex(ClientError, "requires HTTPS"):
            JsonClient("https://example.test", None, "Remote", 5)
        requests = []

        def redirect(path, body, headers):
            requests.append(path)
            if path == "/move":
                return 302, {"Location": "/elsewhere"}, {}
            return 200, {}, {"should": "not see this redirect"}

        with json_service(redirect) as url:
            client = JsonClient(url, "secret", "Redirect fixture", 5)
            with self.assertRaisesRegex(ClientError, "HTTP 302"):
                client.send("/move")
        self.assertEqual(requests, ["/move"])


if __name__ == "__main__":
    unittest.main()
