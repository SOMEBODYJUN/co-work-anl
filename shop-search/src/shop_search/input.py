"""Validate storage and tool arguments; never interpret shopping language."""

from copy import deepcopy
import json
import re

from .providers import ROUTE_NAMES


DEPTHS = {
    "quick": (8, 4, 30),
    "standard": (16, 6, 90),
    "deep": (32, 10, 240),
}
IDENTIFIER = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9_.-]{0,79}\Z")
MARKET = re.compile(r"[a-z]{2}\Z")
ENTRY_KINDS = {"plan", "source", "candidate", "evidence", "review", "assessment", "checkpoint"}
ASSESSMENT_STATUSES = {"recommended", "options", "insufficient", "no_match"}


def object_fields(value, field, fields):
    if not isinstance(value, dict):
        raise ValueError(f"{field} must be an object")
    unsupported = value.keys() - fields
    if unsupported:
        raise ValueError(
            f"{field} has unsupported fields: {', '.join(sorted(unsupported))}. "
            "In v2 the AI records requirements, risks, candidates and evidence in journal entries."
        )
    return value


def string(value, field, limit=1200):
    if not isinstance(value, str) or not value.strip() or len(value) > limit:
        raise ValueError(f"{field} must contain 1–{limit} characters of text")
    if any(0xD800 <= ord(char) <= 0xDFFF for char in value):
        raise ValueError(f"{field} must be valid Unicode text")
    return value


def identifier(value, field):
    if not isinstance(value, str) or not IDENTIFIER.fullmatch(value):
        raise ValueError(f"{field} must be an alphanumeric identifier")
    return value


def choice(value, field, choices):
    if not isinstance(value, str) or value not in choices:
        raise ValueError(f"{field} must be one of {', '.join(sorted(choices))}")
    return value


def items(value, field, limit):
    if not isinstance(value, list) or len(value) > limit:
        raise ValueError(f"{field} must be an array with at most {limit} items")
    return value


def budget(value, depth):
    value = object_fields(value, "budget", {"max_queries", "result_limit", "max_seconds",
                                            "max_reads", "max_http_requests"})
    limits = {"max_queries": (0, 1000), "result_limit": (1, 20), "max_seconds": (1, 86400)}
    result = {}
    for (key, (lower, upper)), default in zip(limits.items(), DEPTHS[depth]):
        number = value.get(key, default)
        if type(number) is not int or not lower <= number <= upper:
            raise ValueError(f"budget.{key} must be an integer between {lower} and {upper}")
        result[key] = number
    for key, maximum in (("max_reads", 200), ("max_http_requests", 4000)):
        if key in value:
            number = value[key]
            if type(number) is not int or not 0 <= number <= maximum:
                raise ValueError(f"budget.{key} must be an integer between 0 and {maximum}")
            result[key] = number
    return result


def normalize_request(value, *, now=None):
    """Preserve the user's words; defaults only select region and tool budgets."""
    item = object_fields(value, "request", {"need", "market", "depth", "budget"})
    need = string(item.get("need"), "need", 12000)
    market = item.get("market", "cn")
    if not isinstance(market, str) or not MARKET.fullmatch(market):
        raise ValueError("market must be a lowercase two-letter region code")
    depth = choice(item.get("depth", "standard"), "depth", DEPTHS)
    return {"need": need, "market": market, "depth": depth, "budget": budget(item.get("budget", {}), depth)}


def normalize_queries(value):
    normalized = []
    for query in items(value, "queries", 100):
        if isinstance(query, str):
            normalized.append(string(query, "query", 1500))
            continue
        item = object_fields(query, "query", {"query", "axis", "purpose", "provider"})
        record = {"query": string(item.get("query"), "query", 1500)}
        if "provider" in item:
            record["provider"] = choice(item["provider"], "query.provider", ROUTE_NAMES)
        for key, limit in (("axis", 120), ("purpose", 1000)):
            if key in item:
                record[key] = string(item[key], f"query.{key}", limit)
        normalized.append(record)
    return normalized


def normalize_entries(value, existing_entries, query_ids=()):
    """Check IDs and JSON structure, without rating any claim or recommendation."""
    incoming = items(value, "entries", 200)
    known = {entry["id"] for entry in existing_entries} | set(query_ids)
    candidates = {entry["id"] for entry in existing_entries if entry["kind"] == "candidate"}
    normalized = []
    for raw in incoming:
        entry = object_fields(raw, "entry", {"id", "kind", "author", "content", "references"})
        entry_id = identifier(entry.get("id"), "entry.id")
        if entry_id in known:
            raise ValueError(f"Duplicate entry ID: {entry_id}")
        kind = choice(entry.get("kind"), "entry.kind", ENTRY_KINDS)
        author = string(entry.get("author"), "entry.author", 200)
        content = entry.get("content")
        if not isinstance(content, dict):
            raise ValueError("entry.content must be an object")
        try:
            encoded = json.dumps(content, ensure_ascii=False, allow_nan=False)
        except (ValueError, TypeError, RecursionError):
            raise ValueError("entry.content must contain finite JSON data") from None
        if len(encoded) > 500000:
            raise ValueError("entry.content exceeds the 500000 character storage limit")
        # Deep copy also prevents a caller from editing a saved record in memory.
        content = json.loads(encoded)
        references = items(entry.get("references", []), "entry.references", 1000)
        for reference in references:
            identifier(reference, "reference")
            if reference not in known:
                raise ValueError(f"Unknown reference: {reference}; append referenced records first")
        if len(set(references)) != len(references):
            raise ValueError("entry.references contains duplicate IDs")
        if kind == "assessment":
            choice(content.get("status"), "assessment.status", ASSESSMENT_STATUSES)
            string(content.get("summary"), "assessment.summary", 30000)
            recommended = items(content.get("recommended"), "assessment.recommended", 100)
            for candidate in recommended:
                identifier(candidate, "assessment.recommended item")
                if candidate not in candidates:
                    raise ValueError(f"Assessment references an unknown candidate entry: {candidate}")
            if len(set(recommended)) != len(recommended):
                raise ValueError("assessment.recommended contains duplicate IDs")
            # The AI owns the status and its reasoning; no evidence count or keyword gate.
        normalized.append({"id": entry_id, "kind": kind, "author": author,
                           "content": content, "references": deepcopy(references)})
        known.add(entry_id)
        if kind == "candidate":
            candidates.add(entry_id)
    return normalized
