"""Assess exact product claims using evidence supplied by a researcher."""

from collections import defaultdict
from datetime import datetime, timezone
from unicodedata import normalize
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit


INDEPENDENT_TYPES = {"regulator", "independent_test"}
INTERESTED_TYPES = {"official_spec", "seller"}
KNOWN_TRACKERS = {"fbclid", "gclid", "msclkid"}
DECIDED = {"pass", "fail"}


def _label_key(label: str) -> str:
    return " ".join(normalize("NFKC", label).casefold().split())


def _url_key(url: str) -> str:
    try:
        parts = urlsplit(url.strip())
    except ValueError:
        return _label_key(url)
    if parts.scheme not in {"http", "https"} or not parts.hostname:
        return _label_key(url)
    query = [
        (key, value)
        for key, value in parse_qsl(parts.query, keep_blank_values=True)
        if not key.casefold().startswith("utm_") and key.casefold() not in KNOWN_TRACKERS
    ]
    return urlunsplit((
        parts.scheme.casefold(), parts.netloc.casefold(), parts.path or "/",
        urlencode(query), "",
    ))


def _source_keys(record: dict) -> set[tuple[str, str]]:
    return {
        ("publisher", _label_key(record["publisher"])),
        ("publication", _url_key(record["origin"])),
        ("publication", _url_key(record["url"])),
    }


def _independent_ids(records: list[dict]) -> set[str]:
    interested = [
        record for record in records
        if record["commercial"] or record["source_type"] in INTERESTED_TYPES
    ]
    interested_publishers = {_label_key(record["publisher"]) for record in interested}
    interested_urls = {_url_key(record["url"]) for record in interested}
    interested_origins = {_url_key(record["origin"]) for record in interested}
    independent = set()
    for record in records:
        if record["source_type"] not in INDEPENDENT_TYPES or record["commercial"]:
            continue
        publisher = _label_key(record["publisher"])
        url = _url_key(record["url"])
        origin = _url_key(record["origin"])
        if publisher in interested_publishers or url in interested_urls:
            continue
        # A commercial page can cite a directly identified independent original.
        if (origin in interested_origins or origin in interested_urls) and origin != url:
            continue
        independent.add(record["id"])
    return independent


def _source_components(records: list[dict]) -> dict[str, str]:
    parents = {record["id"]: record["id"] for record in records}
    first_seen = {}

    def root(key: str) -> str:
        while parents[key] != key:
            parents[key] = parents[parents[key]]
            key = parents[key]
        return key

    for record in records:
        record_id = record["id"]
        for key in sorted(_source_keys(record)):
            found = root(first_seen.setdefault(key, record_id))
            parents[root(record_id)] = found
    return {record_id: root(record_id) for record_id in parents}


def _outcome(observations: list[bool]) -> str:
    values = set(observations)
    if values == {True, False}:
        return "conflict"
    if True in values:
        return "pass"
    if False in values:
        return "fail"
    return "unknown"


def _dated(value: str) -> datetime:
    date = datetime.fromisoformat(value.replace("Z", "+00:00"))
    return date if date.tzinfo is not None else date.replace(tzinfo=timezone.utc)


def _time_rejection(record: dict, as_of: datetime | None, *, offer: bool) -> str | None:
    if as_of is None:
        return None
    if _dated(record["observed_at"]) > as_of:
        return "later_than_assessment"
    valid_until = record.get("valid_until")
    if offer and valid_until and _dated(valid_until) <= as_of:
        return "expired_offer"
    return None


def _matches(requirement: dict, value: bool | int | float | str) -> bool | None:
    target = requirement["target"]
    rule = requirement["rule"]
    if isinstance(value, bool) != isinstance(target, bool):
        return None
    if isinstance(value, str) != isinstance(target, str):
        return None
    if rule == "eq":
        return value == target
    if isinstance(value, (bool, str)):
        return None
    return value <= target if rule == "lte" else value >= target


def _claim_summary(
    supports: list[tuple[dict, bool]], rejected: dict[str, str],
    independent: set[str], components: dict[str, str],
) -> dict:
    grouped = defaultdict(list)
    for record, _ in supports:
        record_id = record["id"]
        grouped[components[record_id]].append(record_id)
    groups = list(grouped.values())
    return {
        "status": _outcome([result for _, result in supports]),
        "evidence_ids": [record["id"] for record, _ in supports],
        "source_groups": groups,
        "independent_source_count": sum(any(item in independent for item in group) for group in groups),
        "excluded_evidence": rejected,
    }


def _requirement_summary(
    requirement: dict, records: list[dict], independent: set[str],
    components: dict[str, str], as_of: datetime | None,
) -> dict:
    basis = requirement.get("basis", "specification")
    only_independent = requirement.get("independent", False) or basis == "performance"
    factual_types = {"official_spec", "seller"} if basis == "offer" else {"official_spec"}
    accepted = []
    rejected = {}
    for record in records:
        record_id = record["id"]
        reason = _time_rejection(record, as_of, offer=basis == "offer")
        result = _matches(requirement, record["value"])
        if record["scope"] != "exact":
            reason = "variant_not_verified"
        elif reason is None and record_id not in independent:
            if only_independent or record["source_type"] not in factual_types:
                reason = "no_independent_support" if only_independent else "ineligible_source"
        if reason is None and result is None:
            reason = "incompatible_value"
        if reason is None:
            accepted.append((record, result))
        else:
            rejected[record_id] = reason
    return _claim_summary(accepted, rejected, independent, components)


def _risk_summary(
    records: list[dict], independent: set[str], components: dict[str, str],
    as_of: datetime | None,
) -> dict:
    accepted = []
    rejected = {}
    brand = []
    for record in records:
        record_id = record["id"]
        value = record["value"]
        reason = _time_rejection(record, as_of, offer=False)
        if record["scope"] == "brand":
            brand.append(record_id)
            reason = "brand_context_only"
        elif reason is None:
            if not isinstance(value, bool):
                reason = "incompatible_value"
            elif record_id not in independent and not (value is False and record["source_type"] == "official_spec"):
                reason = "no_independent_support"
        if reason is None:
            accepted.append((record, value))
        else:
            rejected[record_id] = reason
    return {**_claim_summary(accepted, rejected, independent, components), "brand_evidence_ids": brand}


def _candidate_status(hard: list[str], risk: str, *, high: bool, has_evidence: bool) -> str:
    if "fail" in hard or risk in {"fail", "conflict"}:
        return "excluded"
    if any(status != "pass" for status in hard) or (high and risk != "pass") or not has_evidence:
        return "unverified"
    return "eligible"


def _dominates(left: dict, right: dict, preferences: list[str]) -> bool:
    better = False
    for key in preferences:
        a = left["requirements"][key]["status"]
        b = right["requirements"][key]["status"]
        if a not in DECIDED or b not in DECIDED or (a == "fail" and b == "pass"):
            return False
        if a == "pass" and b == "fail":
            better = True
    return better


def _fully_reviewed(candidate: dict, preferences: list[str]) -> bool:
    return candidate["risk"]["status"] == "pass" and all(
        candidate["requirements"][key]["status"] in DECIDED for key in preferences
    )


def decide(request: dict) -> dict:
    """Return an auditable decision without treating discovery as verification."""
    requirements = request["requirements"]
    preferences = [requirement["id"] for requirement in requirements if requirement["kind"] == "preference"]
    as_of = _dated(request["as_of"]) if request.get("as_of") else None
    records = request["evidence"]
    independent = _independent_ids(records)
    components = _source_components(records)
    by_claim = defaultdict(list)
    for record in records:
        by_claim[(record["candidate_id"], record["claim"])].append(record)

    candidates = []
    for candidate in request["candidates"]:
        candidate_id = candidate["id"]
        claims = {
            requirement["id"]: _requirement_summary(
                requirement, by_claim[(candidate_id, requirement["id"])], independent, components, as_of,
            )
            for requirement in requirements
        }
        risk = _risk_summary(by_claim[(candidate_id, "risk_review")], independent, components, as_of)
        hard = [claims[item["id"]]["status"] for item in requirements if item["kind"] == "hard"]
        has_evidence = any(item["status"] in DECIDED for item in claims.values())
        status = _candidate_status(hard, risk["status"], high=request["risk"] == "high", has_evidence=has_evidence)
        candidates.append({"id": candidate_id, "status": status, "requirements": claims, "risk": risk})

    eligible = [candidate for candidate in candidates if candidate["status"] == "eligible"]
    best = [
        candidate for candidate in eligible
        if not any(_dominates(other, candidate, preferences) for other in eligible if other is not candidate)
    ]
    if not best:
        status = "no_match" if candidates and all(c["status"] == "excluded" for c in candidates) else "insufficient"
    elif len(best) == 1 and _fully_reviewed(best[0], preferences):
        status = "recommended"
    else:
        status = "options"
    return {"status": status, "recommended": [candidate["id"] for candidate in best], "candidates": candidates}
