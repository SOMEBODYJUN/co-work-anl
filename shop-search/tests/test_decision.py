import unittest

from shop_search.decision import decide


def requirement(claim, target=True, **changes):
    return {"id": claim, "label": claim, "kind": "hard", "rule": "eq", "target": target, **changes}


def evidence(identifier, claim, value=True, **changes):
    url = f"https://sources.example/{identifier}"
    return {
        "id": identifier, "candidate_id": "a", "claim": claim, "value": value,
        "source_type": "independent_test", "url": url, "publisher": identifier,
        "origin": url, "quote": "Recorded observation", "observed_at": "2026-11-01T00:00:00Z",
        "scope": "exact", "commercial": False, **changes,
    }


def assess(requirements, observations, *, risk="standard", candidates=("a",), **changes):
    return decide({
        "risk": risk, "requirements": requirements, "evidence": observations,
        "candidates": [{"id": key, "brand": key, "model": "one", "variant": "cn"} for key in candidates],
        **changes,
    })


class DecisionTests(unittest.TestCase):
    def test_performance_requires_independent_original_support(self):
        claims = [requirement("effect", basis="performance")]
        commercial = [
            evidence("brand-page", "effect", source_type="official_spec", publisher="Brand Group", origin="report-1"),
            evidence("affiliate", "effect", publisher=" ｂｒａｎｄ   group "),
            evidence("republished", "effect", origin="report-1"),
        ]
        for records in [commercial, commercial[1:2] + [evidence("brand-page", "effect", source_type="seller", publisher="Brand Group")]]:
            with self.subTest(records=records):
                output = assess(claims, records)
                self.assertEqual(output["status"], "insufficient")
                outcome = output["candidates"][0]["requirements"]["effect"]
                self.assertEqual(outcome["status"], "unknown")
                self.assertEqual(outcome["evidence_ids"], [])

        original = evidence("independent-original", "effect")
        advertisement = evidence(
            "advertisement", "effect", source_type="seller", commercial=True, origin=original["url"],
        )
        output = assess(claims, [*commercial, original, advertisement])
        self.assertEqual(output["recommended"], ["a"])
        audit = output["candidates"][0]["requirements"]["effect"]
        self.assertEqual(audit["evidence_ids"], ["independent-original"])
        self.assertEqual(audit["independent_source_count"], 1)

    def test_source_group_links_share_publisher_origin_or_page(self):
        claims = [requirement("effect", independent=True)]
        records = [
            evidence("primary", "effect", origin="study"),
            evidence("copy", "effect", origin="study", publisher="Shared Publisher"),
            evidence("related", "effect", publisher="shared publisher"),
            evidence("alias", "effect", url="https://SOURCES.example/related?utm_medium=example#extract"),
            evidence("another-study", "effect"),
        ]
        records.append(evidence("malformed-url-origin", "effect", origin="https://[ 传阅来源"))
        outcome = assess(claims, records)["candidates"][0]["requirements"]["effect"]
        self.assertEqual(outcome["independent_source_count"], 3)
        self.assertEqual(outcome["source_groups"], [
            ["primary", "copy", "related", "alias"], ["another-study"], ["malformed-url-origin"],
        ])

    def test_offer_and_specification_source_gates_and_time(self):
        claims = [requirement("price", 100, basis="offer", rule="lte"), requirement("material")]
        records = [
            evidence("old", "price", 120, source_type="seller", valid_until="2026-11-05T00:00:00Z"),
            evidence("latest", "price", 90, source_type="seller"),
            evidence("future", "price", 110, source_type="seller", observed_at="2026-12-01T00:00:00Z"),
            evidence("seller-spec", "material", source_type="seller"),
            evidence("manufacturer-spec", "material", source_type="official_spec"),
        ]
        output = assess(claims, records, as_of="2026-11-08T00:00:00Z")
        self.assertEqual(output["status"], "options")
        candidate = output["candidates"][0]["requirements"]
        self.assertEqual(candidate["price"]["evidence_ids"], ["latest"])
        self.assertEqual(candidate["price"]["excluded_evidence"], {"old": "expired_offer", "future": "later_than_assessment"})
        self.assertEqual(candidate["material"]["evidence_ids"], ["manufacturer-spec"])

    def test_risk_distinguishes_brand_reports_from_exact_findings(self):
        claims = [requirement("compatible")]
        records = [
            evidence("fit", "compatible"),
            evidence("branding", "risk_review", source_type="official_spec"),
            evidence("company-recall", "risk_review", False, scope="brand", source_type="regulator"),
        ]
        unverified = assess(claims, records, risk="high")
        self.assertEqual(unverified["status"], "insufficient")
        self.assertEqual(unverified["candidates"][0]["risk"]["status"], "unknown")
        self.assertEqual(unverified["candidates"][0]["risk"]["brand_evidence_ids"], ["company-recall"])
        self.assertEqual(assess(claims, records)["status"], "options")

        qualified = [*records, evidence("test-risk", "risk_review")]
        self.assertEqual(assess(claims, qualified, risk="high")["status"], "recommended")
        adverse = [*qualified, evidence("regulator-risk", "risk_review", False, source_type="regulator")]
        adverse_output = assess(claims, adverse)
        self.assertEqual(adverse_output["status"], "no_match")
        self.assertEqual(adverse_output["candidates"][0]["risk"]["status"], "conflict")

    def test_brand_scope_and_incompatible_value_cannot_meet_exact_requirement(self):
        claims = [requirement("seller_count", 1, independent=True)]
        records = [
            evidence("bool", "seller_count"),
            evidence("other-variant", "seller_count", 1, scope="brand"),
        ]
        result = assess(claims, records)["candidates"][0]["requirements"]["seller_count"]
        self.assertEqual(result["status"], "unknown")
        self.assertEqual(result["excluded_evidence"], {"bool": "incompatible_value", "other-variant": "variant_not_verified"})

    def test_preference_dominance_requires_comparable_evidence(self):
        claims = [requirement("fit"), requirement("quieter", kind="preference")]
        records = [
            evidence("fit-a", "fit"), evidence("fit-b", "fit", candidate_id="b"),
            evidence("quiet-a", "quieter"), evidence("risk-a", "risk_review"),
        ]
        open_result = assess(claims, records, candidates=("a", "b"))
        self.assertEqual(open_result["status"], "options")
        self.assertEqual(open_result["recommended"], ["a", "b"])

        decided = assess(claims, [*records, evidence("quiet-b", "quieter", False, candidate_id="b")], candidates=("a", "b"))
        self.assertEqual(decided["status"], "recommended")
        self.assertEqual(decided["recommended"], ["a"])


if __name__ == "__main__":
    unittest.main()
