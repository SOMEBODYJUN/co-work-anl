"""Exercise provider contracts through a loopback HTTP server."""

from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from threading import Thread
import unittest
from unittest.mock import patch
from urllib.parse import parse_qs
from urllib.request import ProxyHandler, build_opener

from shop_search.providers import (
    OfflineProvider, ProviderError, SearxngProvider, TavilyProvider, configured_provider, provider_status,
)


@contextmanager
def searxng_server(*responses):
    requests = []
    pending = iter(responses)

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            form = self.rfile.read(int(self.headers["Content-Length"]))
            if self.headers.get("Content-Type") == "application/json":
                requests.append((self.path, json.loads(form), self.headers.get("Authorization")))
            else:
                requests.append((self.path, parse_qs(form.decode("ascii"))))
            status, headers, body = next(pending, (500, {}, b"Unexpected request"))
            self.send_response(status)
            for name, value in headers.items():
                self.send_header(name, value)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            pass

    with HTTPServer(("127.0.0.1", 0), Handler) as server:
        thread = Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True)
        thread.start()
        try:
            yield f"http://127.0.0.1:{server.server_port}/searxng/", requests
        finally:
            server.shutdown()
            thread.join()


def response(results):
    return 200, {"Content-Type": "application/json"}, json.dumps({"results": results}).encode("utf-8")


class ProviderTests(unittest.TestCase):
    def test_offline_provider_has_no_live_leads(self):
        self.assertEqual(OfflineProvider().search("购物", market="cn", limit=2), [])

    def test_chinese_queries_are_form_encoded_and_leads_are_bounded(self):
        good_url = "https://example.test/item?edition=2"
        other_url = "https://example.test/item?edition=3"
        rows = [
            {"url": "javascript:alert(1)", "title": "invalid"},
            {"url": "https://user:foot@example.test/item", "title": "invalid credentials"},
            {"url": good_url, "title": " 清洁\n片 ", "content": "详情", "engine": "demo"},
            {"url": good_url, "title": "duplicate"},
            {"url": other_url, "title": None, "content": "x" * 3000},
        ]
        with searxng_server(response(rows), response([])) as (url, requests):
            provider = SearxngProvider(url)
            query = "清洁片 & 杯 + 安全"
            result = provider.search(query, market="CN", limit=1)
            expected = {"url": good_url, "title": "清洁 片", "snippet": "详情", "engine": "demo"}
            self.assertEqual(result, [expected])
            result[0]["url"] = "changed"
            results = provider.search(query, market="cn", limit=2)
            self.assertEqual(results[0], expected)
            self.assertEqual(results[1], {"url": other_url, "title": "", "snippet": "x" * 2000})
            self.assertEqual(provider.requests_made, 1)
            self.assertEqual(provider.search(query, market="global", limit=2), [])
            self.assertEqual(provider.requests_made, 2)
            self.assertEqual(requests[0], ("/searxng/search", {"q": [query], "format": ["json"],
                                                              "language": ["zh-CN"], "categories": ["general"]}))
            self.assertEqual(requests[1][1]["language"], ["all"])

    def test_retry_on_transient_error_and_report_disabled_json(self):
        with searxng_server((502, {}, b"temporary"), response([]), (403, {}, b"secret")) as (url, requests):
            provider = SearxngProvider(url)
            self.assertEqual(provider.search("first", market="cn", limit=5), [])
            with self.assertRaisesRegex(ProviderError, "403.*search.formats") as error:
                provider.search("private-query", market="cn", limit=5)
            self.assertNotIn("private-query", str(error.exception))
            self.assertNotIn("secret", str(error.exception))
            self.assertEqual(len(requests), 3)

    def test_redirects_and_rate_limit_do_not_send_additional_queries(self):
        location = "/elsewhere?secret=abc"
        with searxng_server((302, {"Location": location}, b""),
                            (429, {"Retry-After": "120"}, b"")) as (url, requests):
            provider = SearxngProvider(url)
            with self.assertRaisesRegex(ProviderError, "HTTP 302") as error:
                provider.search("first", market="cn", limit=5)
            self.assertNotIn(location, str(error.exception))
            with self.assertRaisesRegex(ProviderError, "pause"):
                provider.search("second", market="cn", limit=5)
            with self.assertRaisesRegex(ProviderError, "rate limit"):
                provider.search("third", market="cn", limit=5)
            self.assertEqual(len(requests), 2)

    def test_rejects_oversized_and_invalid_payloads(self):
        cases = [
            (b"x" * (1024 * 1024 + 1), "size limit"),
            (b"<html>not JSON</html>", "invalid JSON"),
            (b'{"results":{}}', "no results list"),
            (b'{"results":[],"unresponsive_engines":[["demo","timeout"]]}', "unresponsive engines"),
        ]
        for body, message in cases:
            with self.subTest(message=message):
                with searxng_server((200, {}, body)) as (url, requests):
                    with self.assertRaisesRegex(ProviderError, message):
                        SearxngProvider(url).search("request", market="cn", limit=4)
                    self.assertEqual(len(requests), 1)

    def test_refuses_invalid_base_url_or_configuration(self):
        for url in ("http://example.test", "https://user:secret@example.test", "https://example.test/?a=b",
                    "https://example.test/#frag", "https://example.test:bad", "file:///tmp/response"):
            with self.subTest(url=url), self.assertRaises(ProviderError):
                SearxngProvider(url)
        with self.assertRaisesRegex(ProviderError, "timeout"):
            SearxngProvider("https://example.test", timeout=float("nan"))
        with self.assertRaisesRegex(ProviderError, "retries"):
            SearxngProvider("https://example.test", retries=10)

    def test_tavily_sends_chinese_query_and_accounts_for_cache_hits(self):
        key = "test-key"
        lead = {"url": "https://example.test/item", "title": "清洁泡腾片", "content": "摘要"}
        payload = {"results": [lead, lead], "usage": {"credits": 1}}
        with searxng_server((200, {}, json.dumps(payload).encode())) as (url, requests):
            with patch.object(TavilyProvider, "_endpoint", url):
                provider = TavilyProvider(key)
                provider._opener = build_opener(ProxyHandler({}))
                expected = [{"url": lead["url"], "title": lead["title"], "snippet": "摘要"}]
                self.assertEqual(provider.search("茶垢 泡腾片", market="cn", limit=3), expected)
                self.assertEqual(provider.last_credits, 1)
                self.assertEqual(provider.search("茶垢 泡腾片", market="cn", limit=2), expected)
                self.assertEqual(provider.last_credits, 0)
                self.assertEqual(provider.requests_made, 1)
        self.assertEqual(len(requests), 1)
        _, body, authorization = requests[0]
        self.assertEqual((body["query"], body["country"], body["search_depth"]), ("茶垢 泡腾片", "china", "basic"))
        self.assertTrue(body["include_usage"])
        self.assertFalse(body["auto_parameters"])
        self.assertEqual(authorization, "Bearer " + key)
        self.assertNotIn(key, str(body))

    def test_explicit_provider_missing_key_does_not_fall_back(self):
        with patch.dict("os.environ", {"SHOP_SEARCH_SEARXNG_URL": "https://example.test"}, clear=True):
            self.assertEqual(provider_status(configured_provider()), {"provider": "searxng", "configured": True})
            self.assertEqual(provider_status(configured_provider("tavily")),
                             {"provider": "tavily", "configured": False})


if __name__ == "__main__":
    unittest.main()
