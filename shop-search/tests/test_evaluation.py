import unittest

from shop_search.evaluation import evaluate


class EvaluationTest(unittest.TestCase):
    def test_regression_decisions_and_evidence(self):
        result = evaluate()
        self.assertTrue(result["all_passed"], [row for row in result["cases"] if not row["passed"]])
        self.assertEqual(result["passed"], result["case_count"])
        self.assertEqual(
            result["metrics"]["engine"]["correct_abstentions"], result["abstention_cases"]
        )

        cases = {row["case"]: row for row in result["cases"]}
        self.assertEqual(cases["bottle-independent-evidence"]["engine"]["recommended"], ["niche-cn"])
        self.assertEqual(cases["bottle-missing-independent-evidence"]["engine"]["status"], "insufficient")
        for baseline in ("first_result", "raw_page_count"):
            self.assertTrue(cases["caliper-unambiguous-fit"][baseline]["matches_decision"])
            self.assertTrue(cases["bottle-independent-evidence"][baseline]["unsupported_recommendation"])
