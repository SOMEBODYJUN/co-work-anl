"""Exercise provider contracts through a loopback HTTP server."""

from contextlib import contextmanager
from email.utils import formatdate
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
import time
import unittest
from unittest.mock import patch
from urllib.parse import parse_qs
from urllib.request import ProxyHandler, build_opener

from shop_search.providers import (
    OfflineProvider, ProviderBudgetExhausted, ProviderError, ProviderUnavailable,
    SearxngProvider, TavilyProvider, configured_provider, provider_status,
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

    def test_route_persists_retry_after_and_uses_a_distinct_service(self):
        lead = {"url": "https://example.test/sku", "title": "杯子清洁片"}
        retry_until = int(time.time()) + 90
        limited = (429, {"Retry-After": formatdate(retry_until, usegmt=True)}, b"Rate limited")
        with (TemporaryDirectory() as workspace,
              searxng_server(limited, response([lead])) as (first_url, first_calls),
              searxng_server(response([lead]), response([lead])) as (second_url, second_calls),
              patch.dict("os.environ", {
                  "SHOP_SEARCH_PROVIDER": "auto",
                  "SHOP_SEARCH_ROUTE": "searxng,searxng_secondary",
                  "SHOP_SEARCH_SEARXNG_URL": first_url,
                  "SHOP_SEARCH_SEARXNG_SECONDARY_URL": second_url,
              }, clear=True)):
            directory = Path(workspace)
            first = configured_provider(state_dir=directory)
            self.assertEqual(provider_status(first), {
                "provider": "auto", "configured": True, "routes": ["searxng", "searxng_secondary"],
            })
            result = first.search("water cup", market="cn", limit=3)
            self.assertEqual(result[0]["provider"], "searxng_secondary")
            self.assertEqual(first.last_provider, "searxng_secondary")
            self.assertEqual(first.requests_made, 2)
            self.assertEqual(first.last_attempts[0]["status"], "rate_limited")
            self.assertEqual(first.last_attempts[0]["http_status"], 429)
            self.assertAlmostEqual(first.last_attempts[0]["retry_at"], retry_until, delta=0.5)

            reopened = configured_provider(state_dir=directory)
            reopened.search("second request", market="cn", limit=3)
            self.assertEqual([item["status"] for item in reopened.last_attempts], ["cooldown", "results"])
            self.assertEqual([item["http_requests"] for item in reopened.last_attempts], [0, 1])
            self.assertEqual(len(first_calls), 1)
            self.assertEqual(len(second_calls), 2)
            with patch("shop_search.providers.time.time", return_value=retry_until + 1):
                direct = configured_provider("searxng", state_dir=directory)
                direct.search("new request after cooldown", market="cn", limit=3)
            self.assertEqual(len(first_calls), 2)

    def test_route_empty_and_budget_exhaustion_preserve_attempts(self):
        lead = {"url": "https://example.test/sku"}
        with (searxng_server(response([]), (502, {}, b"upstream")) as (first_url, first_calls),
              searxng_server(response([lead])) as (second_url, second_calls),
              patch.dict("os.environ", {
                  "SHOP_SEARCH_PROVIDER": "auto",
                  "SHOP_SEARCH_SEARXNG_URL": first_url,
                  "SHOP_SEARCH_SEARXNG_SECONDARY_URL": second_url,
              }, clear=True)):
            route = configured_provider()
            self.assertEqual(route.max_http_attempts, 4)
            self.assertEqual(route.search("query", market="cn", limit=2)[0]["provider"],
                             "searxng_secondary")
            self.assertEqual([item["status"] for item in route.last_attempts], ["empty", "results"])
            with self.assertRaises(ProviderBudgetExhausted):
                route.search("other query", market="cn", limit=2, attempt_budget=1)
            self.assertEqual([item["http_requests"] for item in route.last_attempts], [1, 0])
            self.assertEqual(len(first_calls), 2)
            self.assertEqual(len(second_calls), 1)

    def test_repeated_route_does_not_resend_to_same_endpoint(self):
        limited = (429, {"Retry-After": "60"}, b"Rate limited")
        with (searxng_server(limited) as (url, calls),
              patch.dict("os.environ", {
                  "SHOP_SEARCH_PROVIDER": "auto",
                  "SHOP_SEARCH_SEARXNG_URL": url,
                  "SHOP_SEARCH_SEARXNG_SECONDARY_URL": url.rstrip("/"),
              }, clear=True)):
            route = configured_provider()
            self.assertEqual(provider_status(route)["routes"], ["searxng"])
            with self.assertRaises(ProviderUnavailable) as error:
                route.search("query", market="cn", limit=3)
            self.assertTrue(error.exception.retryable)
            self.assertEqual(len(calls), 1)

    def test_cooling_route_does_not_pause_queries_when_next_route_is_reachable(self):
        limited = (429, {"Retry-After": "60"}, b"Rate limited")
        degraded = (200, {}, b'{"results":[],"unresponsive_engines":[["engine","timeout"]]}')
        with (searxng_server(limited) as (first_url, first_calls),
              searxng_server(response([]), degraded, response([{"url": "https://example.test/sku"}]))
              as (second_url, second_calls),
              patch.dict("os.environ", {
                  "SHOP_SEARCH_PROVIDER": "auto",
                  "SHOP_SEARCH_SEARXNG_URL": first_url,
                  "SHOP_SEARCH_SEARXNG_SECONDARY_URL": second_url,
              }, clear=True)):
            route = configured_provider()
            self.assertEqual(route.search("no leads", market="cn", limit=3), [])
            with self.assertRaises(ProviderError) as error:
                route.search("degraded query", market="cn", limit=3)
            self.assertNotIsInstance(error.exception, ProviderUnavailable)
            found = route.search("next query", market="cn", limit=3)
            self.assertEqual(found[0]["provider"], "searxng_secondary")
            self.assertEqual(len(first_calls), 1)
            self.assertEqual(len(second_calls), 3)

    def test_cache_survives_new_provider_instances_with_no_network_use(self):
        lead = {"url": "https://example.test/sku", "title": "杯"}
        with (TemporaryDirectory() as workspace,
              searxng_server(response([lead])) as (url, calls)):
            path = Path(workspace) / "provider"
            first = SearxngProvider(url, state_dir=path)
            expected = first.search("private keyword", market="cn", limit=3)
            second = SearxngProvider(url, state_dir=path)
            self.assertEqual(second.search("private keyword", market="cn", limit=2, attempt_budget=0), expected)
            self.assertTrue(second.last_attempts[0]["cache_hit"])
            self.assertEqual(second.last_attempts[0]["http_requests"], 0)
            self.assertEqual(len(calls), 1)
            saved = next(path.glob("*.json"))
            self.assertNotIn("private keyword", saved.read_text())
            self.assertEqual(saved.stat().st_mode & 0o777, 0o600)


if __name__ == "__main__":
    unittest.main()
