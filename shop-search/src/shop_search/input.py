"""Validate the structured evidence ledger before it enters the workflow."""

from datetime import datetime
from math import isfinite
import re
from urllib.parse import urlsplit


DEPTHS = {
    "quick": (8, 4, 30),
    "standard": (16, 6, 90),
    "deep": (32, 10, 240),
}
SOURCE_TYPES = {"regulator", "independent_test", "official_spec", "seller", "user_report"}
IDENTIFIER = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9_.-]{0,79}\Z")
MARKET = re.compile(r"[a-z]{2}\Z")
HIGH_RISK = re.compile(
    r"饮水|生物膜|消毒|杀菌|食品|饮料|婴儿|儿童|保健品|护肤|药品|清洁剂|清洁片|"
    r"充电器|锂电|电池|电器|插座|加热|安全座椅|"
    r"\b(?:food|drinking|disinfect\w*|cleaning tablets?|cleaners?|infants?|children|"
    r"child|supplements?|skincare|medications?|batter(?:y|ies)|chargers?|appliances?)\b",
    re.IGNORECASE,
)

REQUEST_FIELDS = {
    "need", "category", "market", "risk", "depth", "as_of", "budget", "terminology",
    "alternatives", "constraints", "assumptions", "requirements", "candidates", "evidence",
}


def object_fields(value, field, fields):
    if not isinstance(value, dict):
        raise ValueError(f"{field} must be an object")
    if value.keys() - fields:
        raise ValueError(f"{field} has unsupported fields")
    return value


def items(value, field, limit):
    if not isinstance(value, list) or len(value) > limit:
        raise ValueError(f"{field} must contain at most {limit} items")
    return value


def string(value, field, limit=1024):
    if (not isinstance(value, str) or not value.strip() or len(value) > limit
            or any(ord(char) < 32 or ord(char) == 127 for char in value)):
        raise ValueError(f"{field} must contain 1–{limit} characters of single-line text")
    return value.strip()


def identifier(value, field):
    if not isinstance(value, str) or not IDENTIFIER.fullmatch(value):
        raise ValueError(f"{field} must be an alphanumeric identifier")
    return value


def choice(value, field, choices):
    if not isinstance(value, str) or value not in choices:
        raise ValueError(f"{field} must be one of {', '.join(sorted(choices))}")
    return value


def scalar(value, field):
    if type(value) is bool:
        return value
    if type(value) is int and abs(value) <= 10**15:
        return value
    if type(value) is float and isfinite(value) and abs(value) <= 10**15:
        return value
    if isinstance(value, str):
        return string(value, field, 400)
    raise ValueError(f"{field} must be a boolean, a finite number, or a string")


def flag(value, field):
    if type(value) is not bool:
        raise ValueError(f"{field} must be true or false")
    return value


def timestamp(value, field):
    value = string(value, field, 40)
    try:
        parsed = datetime.fromisoformat(value)
        if "T" in value and parsed.utcoffset() is not None:
            return parsed
    except ValueError:
        pass
    raise ValueError(f"{field} must use ISO 8601 with a UTC offset")


def web_url(value, field):
    value = string(value, field, 1600)
    try:
        parsed = urlsplit(value)
        if (parsed.scheme in {"https", "http"} and parsed.hostname and parsed.username is None
                and parsed.password is None and not any(char.isspace() for char in value)):
            _ = parsed.port
            return value
    except ValueError:
        pass
    raise ValueError(f"{field} must be an HTTP(S) URL without credentials")


def budget(value, depth):
    value = object_fields(value, "budget", {"max_queries", "result_limit", "max_seconds"})
    limits = {
        "max_queries": (0, 100),
        "result_limit": (1, 20),
        "max_seconds": (1, 900),
    }
    settled = {}
    for (key, (lower, upper)), default in zip(limits.items(), DEPTHS[depth]):
        number = value.get(key, default)
        if type(number) is not int or not lower <= number <= upper:
            raise ValueError(f"budget.{key} must be an integer between {lower} and {upper}")
        settled[key] = number
    return settled


def parse_requirement(value):
    name = "requirement"
    item = object_fields(value, name, {"id", "label", "kind", "rule", "target", "independent", "basis"})
    rule = choice(item.get("rule"), f"{name}.rule", {"eq", "lte", "gte"})
    target = scalar(item.get("target"), f"{name}.target")
    if rule != "eq" and type(target) not in {int, float}:
        raise ValueError("Numerical requirement rules need a numerical target")
    key = identifier(item.get("id"), f"{name}.id")
    if key == "risk_review":
        raise ValueError("risk_review is reserved for the risk evidence protocol")
    return {
        "id": key,
        "label": string(item.get("label"), f"{name}.label", 200),
        "kind": choice(item.get("kind"), f"{name}.kind", {"hard", "preference"}),
        "rule": rule,
        "target": target,
        "independent": flag(item.get("independent"), f"{name}.independent"),
        "basis": choice(item.get("basis", "specification"), f"{name}.basis",
                        {"offer", "specification", "performance"}),
    }


def parse_candidate(value):
    item = object_fields(value, "candidate", {"id", "brand", "model", "variant"})
    return {
        "id": identifier(item.get("id"), "candidate.id"),
        **{key: string(item.get(key), f"candidate.{key}", 140) for key in ("brand", "model", "variant")},
    }


def parse_evidence(value, candidate_ids, requirements, as_of):
    labels = {"id", "candidate_id", "claim", "value", "source_type", "url", "publisher", "origin",
              "quote", "observed_at", "scope", "commercial", "valid_until"}
    item = object_fields(value, "evidence", labels)
    candidate_id = identifier(item.get("candidate_id"), "evidence.candidate_id")
    if candidate_id not in candidate_ids:
        raise ValueError("Evidence references an unknown candidate")
    claim = identifier(item.get("claim"), "evidence.claim")
    if claim != "risk_review" and claim not in requirements:
        raise ValueError("Evidence references an unknown requirement")
    claim_value = scalar(item.get("value"), "evidence.value")
    target = True if claim == "risk_review" else requirements[claim]["target"]
    if type(target) in {int, float}:
        same_type = type(claim_value) in {int, float}
    else:
        same_type = type(claim_value) is type(target)
    if not same_type:
        raise ValueError("Evidence value must match the type of the requirement target")
    observed = timestamp(item.get("observed_at"), "evidence.observed_at")
    if observed > as_of:
        raise ValueError("Evidence must be observed by the report's as_of time")
    result = {
        "id": identifier(item.get("id"), "evidence.id"),
        "candidate_id": candidate_id,
        "claim": claim,
        "value": claim_value,
        "source_type": choice(item.get("source_type"), "evidence.source_type", SOURCE_TYPES),
        "url": web_url(item.get("url"), "evidence.url"),
        "publisher": string(item.get("publisher"), "evidence.publisher", 200),
        "origin": string(item.get("origin"), "evidence.origin", 250),
        "quote": string(item.get("quote"), "evidence.quote", 2500),
        "observed_at": item["observed_at"],
        "scope": choice(item.get("scope"), "evidence.scope", {"exact", "brand"}),
        "commercial": flag(item.get("commercial"), "evidence.commercial"),
    }
    if "valid_until" in item:
        if timestamp(item["valid_until"], "evidence.valid_until") < observed:
            raise ValueError("Evidence expiry precedes observation")
        result["valid_until"] = item["valid_until"]
    return result


def unique(records, field):
    indexed = {record["id"]: record for record in records}
    if len(indexed) != len(records):
        raise ValueError(f"{field} contains duplicate IDs")
    return indexed


def normalize_request(value, *, now):
    item = object_fields(value, "request", REQUEST_FIELDS)
    need = string(item.get("need"), "need", 1200)
    category = string(item.get("category", need), "category", 1200)
    depth = choice(item.get("depth", "standard"), "depth", DEPTHS)
    market = item.get("market", "cn")
    if not isinstance(market, str) or not MARKET.fullmatch(market):
        raise ValueError("market must be a lowercase two-letter region code")
    risk = choice(item.get("risk", "standard"), "risk", {"standard", "high"})
    if HIGH_RISK.search(f"{need} {category}"):
        risk = "high"
    as_of_value = item.get("as_of", now)
    as_of = timestamp(as_of_value, "as_of")
    if as_of > timestamp(now, "current time"):
        raise ValueError("as_of must not be in the future")
    requirements = [parse_requirement(entry) for entry in items(item.get("requirements", []), "requirements", 35)]
    candidates = [parse_candidate(entry) for entry in items(item.get("candidates", []), "candidates", 60)]
    req_by_id = unique(requirements, "requirements")
    candidate_ids = unique(candidates, "candidates")
    evidence = [
        parse_evidence(entry, candidate_ids, req_by_id, as_of)
        for entry in items(item.get("evidence", []), "evidence", 1000)
    ]
    unique(evidence, "evidence")
    descriptors = {
        key: [string(entry, key, 200) for entry in items(item.get(key, []), key, 20)]
        for key in ("terminology", "alternatives", "constraints", "assumptions")
    }
    return {
        "need": need,
        "category": category,
        "market": market,
        "depth": depth,
        "risk": risk,
        "as_of": as_of_value,
        "budget": budget(item.get("budget", {}), depth),
        "requirements": requirements,
        "candidates": candidates,
        "evidence": evidence,
        **descriptors,
    }
