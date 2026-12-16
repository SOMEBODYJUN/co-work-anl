"""Test the model driver against explicit HTTP contract fixtures."""

from contextlib import contextmanager, redirect_stderr, redirect_stdout
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from io import StringIO
import json
import os
from threading import Thread
import unittest
from unittest.mock import Mock, patch

from shop_search.model_client import ClientError, JsonClient, ResearchTools, TOOL_RESULT_CHARS, _tool_text, main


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
        self.assertEqual(result["model_message"], "Fixture response.")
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
        search_result = json.loads(tool_responses[0]["content"])
        self.assertEqual(search_result["leads"], shop.report["leads"])
        self.assertNotIn("report_pages", search_result)
        self.assertEqual(read_result["source_id"], "s1")
        self.assertEqual(len(read_result["text"]), 16_000)
        self.assertTrue(read_result["truncated_for_model"])
        self.assertEqual(read_result["next_offset"], 16_000)

    def test_model_question_reaches_user_without_becoming_an_assessment(self):
        shop = ShopFixture()
        question = "你描述的情况是突然出现，还是慢慢变化的？"

        def model_route(path, body, headers):
            return 200, {}, {"choices": [{"message": {"content": question}}]}

        with json_service(shop.route) as shop_url, json_service(model_route) as model_url:
            code, out, err = invoke(["--shop-url", shop_url, "--model-base-url", model_url,
                                     "--model", "demo", "resume", RUN_ID])
        self.assertEqual(code, 0, err)
        result = json.loads(out)
        self.assertEqual(result["model_message"], question)
        self.assertEqual(result["driver_status"], "awaiting_model_assessment")
        self.assertIsNone(result["decision"])
        self.assertTrue(all(body is None for _, body, _ in shop.requests))

    def test_resume_marks_shortened_source_and_recovers_exception_without_new_read(self):
        shop = ShopFixture()
        original = "甲🐋" * 1000 + "范围例外"
        source = {"id": "s1", "kind": "source", "author": "shop-search/jina-reader",
                  "content": {"status": "read", "text": original, "truncated": False}}
        shop.report["entries"].append(source)
        calls = [
            chat_call("get_research_report", {}, "page"),
            chat_call("get_saved_entry_text", {"entry_id": "s1", "offset": 1800}, "tail"),
            {"choices": [{"message": {"content": "End fixture."}}]},
        ]
        model_requests = []

        def model_route(path, body, headers):
            model_requests.append(body)
            return 200, {}, calls[len(model_requests) - 1]

        with json_service(shop.route) as shop_url, json_service(model_route) as model_url:
            code, _, err = invoke(["--shop-url", shop_url, "--model-base-url", model_url,
                                   "--model", "demo", "resume", RUN_ID])
        self.assertEqual(code, 0, err)
        self.assertIn("get_saved_entry_text", [t["function"]["name"] for t in model_requests[0]["tools"]])
        messages = model_requests[-1]["messages"]
        initial = json.loads(messages[1]["content"])["run"]["recent_entries"][0]
        page, tail = [json.loads(message["content"]) for message in messages if message["role"] == "tool"]
        for preview in (initial, page["records"][0]):
            self.assertTrue(preview["truncated_for_model"])
            self.assertFalse(preview["content"]["truncated"])
            self.assertEqual(preview["truncated_fields"]["text"], {"next_offset": 1800, "total_chars": 2004})
            self.assertEqual(preview["content"]["text"] + tail["text"], original)
        self.assertEqual((tail["entry_id"], tail["offset"], tail["next_offset"]), ("s1", 1800, None))
        self.assertEqual((tail["status"], tail["truncated"], tail["truncated_for_model"]), ("read", False, False))
        self.assertTrue(all(body is None for _, body, _ in shop.requests))

    def test_escaped_pages_keep_reader_partial_flag_and_exact_text(self):
        text = ('"\\\n\t💡' * 3100) + "结尾"
        content = {"status": "partial", "text": text, "truncated": True}
        report = {"run_id": RUN_ID, "entries": [{"id": "s1", "kind": "source", "content": content}]}
        backend = Mock()
        backend.send.side_effect = lambda path, body=None: {**content, "source_id": "s1"} if body else report
        tools = ResearchTools(backend, RUN_ID, "demo", report)
        page = tools.dispatch("read_research_source", {"url": SOURCE_URL})
        self.assertEqual(page["source_id"], "s1")
        self.assertTrue(page["truncated_for_model"])
        recovered = ""
        while True:
            encoded = _tool_text(page)
            self.assertLessEqual(len(encoded), TOOL_RESULT_CHARS)
            self.assertEqual(json.loads(encoded), page)
            self.assertEqual((page["status"], page["truncated"]), ("partial", True))
            self.assertEqual((page["offset"], page["total_chars"]), (len(recovered), len(text)))
            self.assertTrue(page["text"])
            recovered += page["text"]
            if page["next_offset"] is None:
                break
            self.assertEqual(page["next_offset"], len(recovered))
            page = tools.dispatch("get_saved_entry_text", {"entry_id": "s1", "offset": page["next_offset"]})
        self.assertFalse(page["truncated_for_model"])
        self.assertEqual(recovered, text)
        self.assertEqual(content["text"], text)

    def test_long_report_pages_keep_entry_ids_and_recover_review_fields(self):
        rows = [{"id": f"r{i}", "kind": "review", "content": {"note": "\\" * 9000 + str(i)}} for i in range(9)]
        rows.insert(0, {"id": "c", "kind": "candidate", "references": ["q1"],
                        "content": {"extras": [{"对比": '尺"\\\n' * 5200}]}})
        rows.insert(1, {"id": "s", "kind": "source", "content": {"extras": ["z" * 19_000], "status": "partial",
                                                                  "truncated": True, "text": "retained text"}})
        report = {"run_id": RUN_ID, "entries": rows, "decision": {"summary": "z" * 20_000}}
        backend = Mock()
        backend.send.return_value = report
        tools = ResearchTools(backend, RUN_ID, "demo", report)
        context = tools.context()
        self.assertTrue(context["truncated_for_model"])
        self.assertEqual(context["recent_entries"][-1]["id"], "r8")
        self.assertEqual(json.loads(_tool_text(context)), context)
        found = []
        offset = 0
        while offset is not None:
            page = tools.dispatch("get_research_report", {"offset": offset})
            self.assertEqual(json.loads(_tool_text(page)), page)
            self.assertTrue(page["records"])
            found.extend(page["records"])
            offset = page["next_offset"]
            if offset is not None:
                self.assertEqual(offset, len(found))
        self.assertEqual([item["id"] for item in found], [item["id"] for item in rows])
        self.assertTrue(found[0]["record_omitted"])
        args = {"entry_id": found[0]["id"]}
        fragments = []
        while True:
            segment = tools.dispatch("get_saved_entry", args)
            self.assertEqual(json.loads(_tool_text(segment)), segment)
            self.assertEqual(segment["encoding"], "json")
            fragments.append(segment["text"])
            if segment["next_offset"] is None:
                break
            args["offset"] = segment["next_offset"]
        self.assertGreater(len(fragments), 1)
        self.assertEqual(json.loads("".join(fragments)), rows[0])
        with self.assertRaises(ClientError):
            tools.dispatch("get_saved_entry", {"entry_id": "missing"})
        self.assertEqual(found[1]["content"], {"status": "partial", "truncated": True})
        self.assertEqual(found[1]["truncated_fields"]["text"]["next_offset"], 0)
        self.assertEqual(tools.dispatch("get_saved_entry_text", {"entry_id": "s"})["text"], "retained text")
        note = found[-1]
        args = {"entry_id": note["id"], "field": "note", "offset": note["truncated_fields"]["note"]["next_offset"]}
        self.assertEqual(note["content"]["note"] + tools.dispatch("get_saved_entry_text", args)["text"],
                         rows[-1]["content"]["note"])
        for invalid in ({"offset": -1}, {"offset": True}, {"offset": 9002}, {"field": "missing"},
                        {"entry_id": "other"}, {"entry_id": "c", "field": "extras"}, {"run_id": RUN_ID}):
            with self.subTest(invalid=invalid), self.assertRaises(ClientError):
                tools.dispatch("get_saved_entry_text", {**args, **invalid})

    def test_large_search_points_to_new_report_pages_and_skips_older_results(self):
        previous = {"run_id": RUN_ID, "queries": [{"id": "q0"}], "leads": [{"id": "old", "query_id": "q0"}]}
        events = [{"id": f"q{i}", "status": "results", "query": "题" * 1500} for i in range(1, 5)]
        leads = [{"id": f"l{i}", "query_id": events[i % 4]["id"], "snippet": "\\" * 2000} for i in range(16)]
        report = {"run_id": RUN_ID, "queries": previous["queries"] + events, "leads": previous["leads"] + leads}
        backend = Mock()
        backend.send.side_effect = lambda path, body=None: previous if backend.send.call_count == 1 else report
        tools = ResearchTools(backend, RUN_ID, "demo", previous)
        response = tools.dispatch("search_queries", {"queries": [event["query"] for event in events]})
        self.assertEqual(json.loads(_tool_text(response)), response)
        self.assertTrue(response["truncated_for_model"])
        self.assertEqual(response["queries"], events)
        self.assertEqual(response["report_pages"], {"queries": {"offset": 1, "count": 4},
                                                    "leads": {"offset": 1, "count": 16}})
        for kind, expected in (("queries", events), ("leads", leads)):
            offset = response["report_pages"][kind]["offset"]
            recovered = []
            while offset is not None:
                page = tools.dispatch("get_research_report", {"kind": kind, "offset": offset})
                self.assertEqual(json.loads(_tool_text(page)), page)
                self.assertTrue(page["records"])
                recovered.extend(page["records"])
                offset = page["next_offset"]
            self.assertEqual(recovered, expected)
        self.assertEqual([call.args[0] for call in backend.send.call_args_list].count(RUN_PATH + "/resume"), 1)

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
