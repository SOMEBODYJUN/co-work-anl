from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from shop_search.providers import ProviderError
from shop_search.service import load, resume, search


class FixtureProvider:
    name = "fixture"

    def __init__(self, fail_once=False):
        self.fail_once = fail_once
        self.requests_made = 0

    def search(self, query, *, market, limit):
        self.requests_made += 1
        if self.fail_once:
            self.fail_once = False
            raise ProviderError("A provider error safe for the log.")
        return [{"title": "Offline test data", "url": "https://item.test/model#title", "snippet": "Test"}]


class ServiceTests(unittest.TestCase):
    def test_resume_reuses_successful_queries_and_retries_error(self):
        with TemporaryDirectory() as directory:
            directory = Path(directory)
            provider = FixtureProvider(fail_once=True)
            first = search(
                {"need": "螺丝刀", "budget": {"max_queries": 2}}, state_dir=directory, provider=provider,
            )
            self.assertEqual(first["stop_reason"], "query_budget")
            self.assertEqual([event["status"] for event in first["queries"]], ["error", "results"])
            second = resume(first["run_id"], state_dir=directory, provider=provider, extra_queries=2)
            self.assertEqual(second["queries"][2]["query"], first["queries"][0]["query"])
            self.assertEqual(len(second["leads"]), 1)
            self.assertEqual(len(second["leads"][0]["queries"]), 3)
            self.assertEqual(second["budget_used"]["http_requests"], 4)
            self.assertEqual(second["decision"]["status"], "insufficient")
            self.assertEqual(load("latest", state_dir=directory), second)

    def test_exact_duplicate_entities_are_merged_and_variant_preserved(self):
        products = [
            {"id": "a", "brand": "测试品牌", "model": "WA-1", "variant": "CN 64GB"},
            {"id": "b", "brand": "测试品牌", "model": "wa-1", "variant": "ＣＮ 64GB"},
            {"id": "c", "brand": "测试品牌", "model": "WA-1", "variant": "EU 64GB"},
        ]
        with TemporaryDirectory() as directory:
            report = search({"need": "查看收纳", "candidates": products}, state_dir=Path(directory))
        self.assertEqual(report["entity_aliases"], {"b": "a"})
        self.assertEqual([row["id"] for row in report["decision"]["candidates"]], ["a", "c"])

    def test_sensitive_category_elevates_quick_request(self):
        with TemporaryDirectory() as directory:
            report = search(
                {"need": "饮水杯清洁泡腾片", "depth": "quick", "risk": "standard"},
                state_dir=Path(directory),
            )
        self.assertEqual(report["request"]["risk"], "high")
        self.assertEqual(report["query_matrix"][0]["lane"], "safety")

    def test_invalid_resume_preserves_saved_state(self):
        with TemporaryDirectory() as directory:
            directory = Path(directory)
            initial = search({"need": "收纳工具"}, state_dir=directory)
            with self.assertRaisesRegex(ValueError, "unsupported fields"):
                resume(
                    initial["run_id"], state_dir=directory,
                    added_candidates=[{"id": "id", "unsupported": True}],
                )
            self.assertEqual(load(initial["run_id"], state_dir=directory), initial)
            with self.assertRaisesRegex(ValueError, "Invalid run ID"):
                load("../unrelated", state_dir=directory)
