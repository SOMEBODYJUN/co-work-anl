import io
import json
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

from shop_search import reader


class Response(io.BytesIO):
    status = 200


class ReaderTests(unittest.TestCase):
    def setUp(self):
        self.cooldown = patch.object(reader, "_cooldown_until", 0)
        self.cooldown.start()
        self.addCleanup(self.cooldown.stop)
        self.env = patch.dict("os.environ", {}, clear=True)
        self.env.start()
        self.addCleanup(self.env.stop)

    def read_page(self, **fields):
        source = {"url": "https://example.com/item", "content": "316 stainless steel.", **fields}
        with patch.object(reader, "build_opener") as opener:
            opener.return_value.open.return_value = Response(json.dumps({"data": source}).encode())
            return reader.read_source("https://example.com/item")

    def test_sends_target_only_as_post_data_to_fixed_reader(self):
        url = "https://example.com/search?q=茶渍&url=other"
        with patch.object(reader, "build_opener") as opener:
            opener.return_value.open.return_value = Response(
                b'{"data":{"url":"https://example.com/search","title":"Cleaning tablets","content":"Safe test content.",'
                b'"httpStatus":200}}'
            )
            result = reader.read_source(url)
            request = opener.return_value.open.call_args.args[0]
        self.assertEqual(request.full_url, "https://r.jina.ai/")
        self.assertEqual(request.get_method(), "POST")
        self.assertEqual(json.loads(request.data), {
            "url": "https://example.com/search?q=%E8%8C%B6%E6%B8%8D&url=other"
        })
        self.assertEqual(request.get_header("X-robots-txt"), "ShopSearch")
        self.assertEqual(result["status"], "read")
        self.assertEqual(result["title"], "Cleaning tablets")
        self.assertEqual(result["http_requests"], 1)
        self.assertEqual(result["http_status"], 200)
        self.assertEqual(result["origin_http_status"], 200)

    def test_rejects_non_public_or_credentialed_targets_before_network(self):
        invalid = (
            "file:///tmp/item", "http://localhost/item", "http://127.0.0.1/item",
            "http://[::1]/item", "https://example.com:8080/item",
            "https://private.internal/item", "https://account:secret@example.com/item",
            "https://r.jina.ai/item", "https://example.com/item?access_token=secret",
        )
        with patch.object(reader, "build_opener") as opener:
            for url in invalid:
                with self.subTest(url=url):
                    result = reader.read_source(url)
                    self.assertEqual(result["status"], "invalid_url")
                    self.assertIsNone(result["requested_url"])
                    self.assertNotIn("secret", str(result))
            opener.assert_not_called()

    def test_does_not_accept_private_redirect_or_expose_its_text(self):
        result = self.read_page(finalUrl="http://localhost/item", content="Forbidden content")
        self.assertEqual(result["status"], "error")
        self.assertEqual(result["text"], "")
        self.assertIsNone(result["url"])

    def test_origin_status_and_login_shell_are_not_successful_reads(self):
        denied = self.read_page(httpStatus=403)
        login = self.read_page(title="京东-欢迎登录")
        self.assertEqual(denied["status"], "blocked")
        self.assertEqual(denied["origin_http_status"], 403)
        self.assertEqual(login["status"], "blocked")
        self.assertEqual(login["text"], "")

    def test_http_200_browser_challenge_is_not_readable_evidence(self):
        content = "Checking your browser before accessing pubmed.ncbi.nlm.nih.gov ...\n\nPlease wait."
        for title in ("Checking your browser - reCAPTCHA", ""):
            with self.subTest(title=title):
                result = self.read_page(title=title, content=content, httpStatus=200)
                self.assertEqual(result["status"], "blocked")
                self.assertEqual(result["origin_http_status"], 200)
                self.assertEqual(result["text"], "")
        result = self.read_page(title="A guide to checking your browser", content="A guide about cookies.")
        self.assertEqual(result["status"], "read")

    def test_empty_incomplete_and_truncated_pages_are_distinct(self):
        self.assertEqual(self.read_page(content=".")["status"], "empty")
        partial = self.read_page(warning="This page maybe not yet fully loaded.")
        self.assertEqual(partial["status"], "partial")
        self.assertFalse(partial["truncated"])
        limit = self.read_page(content="a" * (reader._MAX_TEXT_CHARS + 20))
        self.assertEqual(limit["status"], "partial")
        self.assertTrue(limit["truncated"])
        self.assertEqual(len(limit["text"]), reader._MAX_TEXT_CHARS)

    def test_rate_limit_preserves_retry_after_and_skips_followup_http(self):
        error = HTTPError("https://r.jina.ai/", 429, "Too Many Requests",
                          {"Retry-After": "90"}, io.BytesIO(b"provider detail"))
        with patch.object(reader, "build_opener") as opener:
            opener.return_value.open.side_effect = error
            result = reader.read_source("https://example.com/item")
            second = reader.read_source("https://example.org/safety")
        self.assertEqual(result["status"], "rate_limited")
        self.assertEqual(result["http_status"], 429)
        self.assertEqual(result["retry_after_seconds"], 90)
        self.assertIsNotNone(result["retry_at"])
        self.assertEqual(second["status"], "rate_limited")
        self.assertEqual(second["http_requests"], 0)
        self.assertNotIn("provider detail", str(result))
        opener.return_value.open.assert_called_once()

    def test_reader_service_retry_after_is_respected(self):
        error = HTTPError("https://r.jina.ai/", 503, "Service Unavailable",
                          {"Retry-After": "120"}, io.BytesIO())
        with patch.object(reader, "build_opener") as opener:
            opener.return_value.open.side_effect = error
            result = reader.read_source("https://example.com/item")
            paused = reader.read_source("https://example.org/item")
        self.assertEqual(result["status"], "rate_limited")
        self.assertEqual(result["http_status"], 503)
        self.assertEqual(result["retry_after_seconds"], 120)
        self.assertEqual(paused["http_requests"], 0)

    def test_response_read_is_bounded_and_json_failure_contains_no_payload(self):
        for raw, message in ((b"x" * (reader._MAX_RESPONSE_BYTES + 1), "size limit"),
                             (b"private helper message", "invalid JSON")):
            with patch.object(reader, "build_opener") as opener:
                opener.return_value.open.return_value = Response(raw)
                result = reader.read_source("https://example.com/item")
            self.assertEqual(result["status"], "error")
            self.assertIn(message, result["error"])
            self.assertNotIn("private helper message", str(result))


if __name__ == "__main__":
    unittest.main()
