"""Run and persist an auditable product research workflow."""

from contextlib import contextmanager
from datetime import UTC, datetime
import fcntl
import json
import os
from pathlib import Path
import re
import time
import unicodedata
from uuid import uuid4

from .decision import decide
from .input import normalize_request
from .planning import coverage, lead_key, query_matrix
from .providers import OfflineProvider, ProviderError, SearchProvider


RUN_ID = re.compile(r"[0-9a-f]{32}\Z")
SCHEMA_VERSION = "1"


def _utc_now():
    return datetime.now(UTC).isoformat()


def _atomic_write(path, data):
    temp = path.with_name(f".{uuid4().hex}.tmp")
    try:
        with os.fdopen(os.open(temp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2, allow_nan=False)
            file.write("\n")
            file.flush()
            os.fsync(file.fileno())
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)


@contextmanager
def _state_lock(state_dir):
    state_dir.mkdir(mode=0o700, parents=True, exist_ok=True)
    with (state_dir / ".lock").open("a", encoding="utf-8") as file:
        fcntl.flock(file, fcntl.LOCK_EX)
        yield


def load(run_id: str, *, state_dir: Path) -> dict:
    """Read an immutable snapshot by ID or the latest completed checkpoint."""
    if run_id == "latest":
        run_id = json.loads((state_dir / "latest.json").read_text(encoding="utf-8"))
    if not isinstance(run_id, str) or not RUN_ID.fullmatch(run_id):
        raise ValueError("Invalid run ID")
    with (state_dir / f"{run_id}.json").open(encoding="utf-8") as file:
        return json.load(file)


def _checkpoint(report, state_dir):
    _atomic_write(state_dir / f"{report['run_id']}.json", report)
    _atomic_write(state_dir / "latest.json", report["run_id"])


def _entity_key(candidate):
    return tuple(
        " ".join(unicodedata.normalize("NFKC", candidate[key]).casefold().split())
        for key in ("brand", "model", "variant")
    )


def _assessment(request):
    entities = {}
    canonical = {}
    aliases = {}
    for candidate in request["candidates"]:
        identity = _entity_key(candidate)
        key = candidate["id"]
        if identity in entities:
            aliases[key] = entities[identity]
        else:
            entities[identity] = key
            canonical[key] = candidate
    records = [
        {**record, "candidate_id": aliases.get(record["candidate_id"], record["candidate_id"])}
        for record in request["evidence"]
    ]
    decision = decide({**request, "candidates": list(canonical.values()), "evidence": records})
    if request["constraints"] or not any(req["kind"] == "hard" for req in request["requirements"]):
        decision.update(status="insufficient", recommended=[])
    return decision, aliases


def _lead_status(results, leads, query):
    added = 0
    for response in results:
        key = lead_key(response["url"])
        if key not in leads:
            leads[key] = {**response, "queries": []}
            added += 1
        if query not in leads[key]["queries"]:
            leads[key]["queries"].append(query)
    return added


def _run(report, state_dir, provider):
    request = report["request"]
    decision, aliases = _assessment(request)
    tasks = query_matrix(request, decision)
    report.update(decision=decision, entity_aliases=aliases, query_matrix=tasks)
    report["unresolved"] = [
        *([{"type": "intent", "message": "Define at least one measurable hard requirement"}]
          if not any(req["kind"] == "hard" for req in request["requirements"]) else []),
        *({"type": "intent", "message": constraint} for constraint in request["constraints"]),
        *([{"type": "candidates", "message": "No verified exact product candidates supplied"}]
          if not request["candidates"] else []),
    ]
    events = report["queries"]
    leads = {lead_key(hit["url"]): hit for hit in report["leads"]}
    previous = {event["query"]: event for event in events}
    deadline = time.monotonic() + request["budget"]["max_seconds"]
    stop_reason = "plan_exhausted"

    def checkpoint():
        report["coverage"] = coverage(tasks, events)
        report["leads"] = list(leads.values())
        report["budget_used"] = {
            "queries": len(events),
            "elapsed_seconds": round(sum(event["seconds"] for event in events), 3),
            "http_requests": sum(event.get("http_requests", 0) for event in events)
            if all("http_requests" in event for event in events) else None,
            "provider_cost": None if events else 0,
        }
        report["updated_at"] = _utc_now()
        _checkpoint(report, state_dir)

    report["stop_reason"] = "in_progress"
    checkpoint()
    offline = isinstance(provider, OfflineProvider)
    if offline:
        stop_reason = "offline_evidence_only"
    else:
        for task in tasks:
            query = task["query"]
            if query in previous and previous[query]["status"] != "error":
                continue
            if len(events) >= request["budget"]["max_queries"]:
                stop_reason = "query_budget"
                break
            if time.monotonic() >= deadline:
                stop_reason = "time_budget"
                break
            started = time.monotonic()
            requests_before = getattr(provider, "requests_made", None)
            event = {**task, "provider": provider.name, "at": _utc_now(), "results": 0, "new_leads": 0}
            try:
                results = provider.search(query, market=request["market"], limit=request["budget"]["result_limit"])
                event["new_leads"] = _lead_status(results, leads, query)
                event["results"] = len(results)
                event["status"] = "results" if results else "empty"
            except ProviderError as exc:
                event.update(status="error", error=str(exc))
            event["seconds"] = round(time.monotonic() - started, 3)
            if isinstance(requests_before, int):
                event["http_requests"] = provider.requests_made - requests_before
            events.append(event)
            checkpoint()
    if stop_reason == "plan_exhausted" and any(
        counts["error"] for counts in coverage(tasks, events).values()
    ):
        stop_reason = "provider_errors"
    report["stop_reason"] = stop_reason
    report["limitations"] = [
        "Search results are discovery leads. Evidence values and source attribution are supplied by an operator or a research agent.",
        "Coverage describes this query matrix. It gives no estimate of total market coverage, product safety, or current inventory.",
    ]
    checkpoint()
    return report


def search(request: dict, *, state_dir: Path, provider: SearchProvider | None = None) -> dict:
    now = _utc_now()
    normalized = normalize_request(request, now=now)
    report = {
        "schema_version": SCHEMA_VERSION,
        "run_id": uuid4().hex,
        "created_at": now,
        "fixed_as_of": "as_of" in request,
        "request": normalized,
        "queries": [],
        "leads": [],
    }
    with _state_lock(state_dir):
        return _run(report, state_dir, provider if provider is not None else OfflineProvider())


def resume(run_id: str, *, state_dir: Path, provider: SearchProvider | None = None,
           extra_queries: int = 0, added_evidence: list | None = None,
           added_candidates: list | None = None, request_updates: dict | None = None) -> dict:
    if type(extra_queries) is not int or not 0 <= extra_queries <= 100:
        raise ValueError("extra_queries must be an integer between 0 and 100")
    if added_evidence is not None and not isinstance(added_evidence, list):
        raise ValueError("added_evidence must be an array")
    if added_candidates is not None and not isinstance(added_candidates, list):
        raise ValueError("added_candidates must be an array")
    if request_updates is not None and (
        not isinstance(request_updates, dict) or request_updates.keys() - {
            "category", "risk", "requirements", "constraints", "assumptions", "terminology", "alternatives",
        }
    ):
        raise ValueError("Unsupported request updates")
    with _state_lock(state_dir):
        report = load(run_id, state_dir=state_dir)
        request = report["request"]
        now = _utc_now()
        if added_evidence or request_updates or not report.get("fixed_as_of"):
            request["as_of"] = now
        request.update(request_updates or {})
        request["budget"]["max_queries"] += extra_queries
        request["evidence"] = [*request["evidence"], *(added_evidence or [])]
        request["candidates"] = [*request["candidates"], *(added_candidates or [])]
        report["request"] = normalize_request(request, now=now)
        return _run(report, state_dir, provider if provider is not None else OfflineProvider())
