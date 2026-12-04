"""Replay the packaged, synthetic purchasing regressions without network access."""

import json
from collections import Counter
from importlib.resources import files
from pathlib import Path
from tempfile import TemporaryDirectory

from .providers import OfflineProvider
from .service import search


def _fixture(name):
    resource = files("shop_search").joinpath("data").joinpath("fixtures").joinpath(f"{name}.json")
    return json.loads(resource.read_text(encoding="utf-8"))


def _verify_checks(decision, checks):
    candidates = {candidate["id"]: candidate for candidate in decision["candidates"]}
    mismatches = []
    for check in checks:
        candidate = candidates.get(check["candidate"], {})
        claim = check["claim"]
        result = (
            candidate.get("risk", {})
            if claim == "risk_review"
            else candidate.get("requirements", {}).get(claim, {})
        )
        observed = result.get("status")
        expected_evidence = check.get("evidence_ids")
        observed_evidence = result.get("evidence_ids", [])
        if observed != check["status"] or (
            expected_evidence is not None and sorted(observed_evidence) != sorted(expected_evidence)
        ):
            mismatches.append(
                {
                    "candidate": check["candidate"],
                    "claim": claim,
                    "expected_status": check["status"],
                    "actual_status": observed,
                    "expected_evidence": expected_evidence,
                    "actual_evidence": observed_evidence,
                }
            )
    return mismatches


def _record(status, recommended, case):
    actual = sorted(recommended)
    expected = sorted(case["recommended"])
    return {
        "status": status,
        "recommended": actual,
        "matches_decision": status == case["status"] and actual == expected,
        "unsupported_recommendation": bool(set(actual).difference(expected)),
        "correct_abstention": not expected and not actual,
    }


def _score(rows, key):
    return {
        "decision_matches": sum(row[key]["matches_decision"] for row in rows),
        "unsupported_recommendations": sum(row[key]["unsupported_recommendation"] for row in rows),
        "correct_abstentions": sum(row[key]["correct_abstention"] for row in rows),
    }


def evaluate() -> dict:
    """Compare the current engine with two fixed heuristics on identical input."""
    rows = []
    with TemporaryDirectory(prefix="shop-search-eval-") as directory:
        for case in _fixture("manifest"):
            request = _fixture(case["fixture"])
            removed = set(case.get("remove_evidence", []))
            request["evidence"] = [entry for entry in request["evidence"] if entry["id"] not in removed]
            report = search(request, state_dir=Path(directory), provider=OfflineProvider())
            decision = report["decision"]
            engine = _record(decision["status"], decision["recommended"], case)
            mismatches = _verify_checks(decision, case["checks"])
            candidate_ids = [candidate["id"] for candidate in request["candidates"]]
            pages = {(entry["candidate_id"], entry["url"]) for entry in request["evidence"]}
            page_counts = Counter(candidate_id for candidate_id, _ in pages)
            most_pages = max(candidate_ids, key=page_counts.__getitem__, default=None)
            rows.append(
                {
                    "case": case["id"],
                    "expected_status": case["status"],
                    "expected_recommended": case["recommended"],
                    "engine": engine,
                    "failed_checks": mismatches,
                    "checks": len(case["checks"]),
                    "passed": engine["matches_decision"] and not mismatches,
                    "first_result": _record(
                        "recommended" if candidate_ids else "insufficient", candidate_ids[:1], case
                    ),
                    "raw_page_count": _record(
                        "recommended" if most_pages else "insufficient",
                        [most_pages] if most_pages else [],
                        case,
                    ),
                }
            )

    return {
        "suite": "regression",
        "dataset": "synthetic",
        "case_count": len(rows),
        "abstention_cases": sum(not row["expected_recommended"] for row in rows),
        "passed": sum(row["passed"] for row in rows),
        "all_passed": all(row["passed"] for row in rows),
        "metrics": {key: _score(rows, key) for key in ("engine", "first_result", "raw_page_count")},
        "cases": rows,
    }
