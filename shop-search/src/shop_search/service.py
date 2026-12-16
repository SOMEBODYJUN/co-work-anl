"""Persist AI research and execute explicit tool calls, without semantic decisions."""

from contextlib import contextmanager
from datetime import UTC, datetime
import fcntl
import json
import os
from pathlib import Path
import re
import time
from uuid import uuid4

from .input import normalize_entries, normalize_queries, normalize_request, string
from .planning import NEXT_ACTION
from .providers import (OfflineProvider, ProviderBudgetExhausted, ProviderError, ProviderUnavailable,
                        SearchProvider, provider_for_query)


RUN_ID = re.compile(r"[0-9a-f]{32}\Z")
SCHEMA_VERSION = 2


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
    """Read the latest checkpoint; refuse to present v1 rule decisions as AI work."""
    state_dir = Path(state_dir)
    if run_id == "latest":
        run_id = json.loads((state_dir / "latest.json").read_text(encoding="utf-8"))
    if not isinstance(run_id, str) or not RUN_ID.fullmatch(run_id):
        raise ValueError("Invalid run ID")
    with (state_dir / f"{run_id}.json").open(encoding="utf-8") as file:
        report = json.load(file)
    if report.get("schema_version") != SCHEMA_VERSION:
        raise ValueError(
            "This is a v1 rule-engine report, not an AI assessment. Original file is preserved. "
            "Start a v2 run with the original need; let the AI review and record reusable sources."
        )
    # Older v2 files may have copied arbitrary extension fields into the decision.
    _project_assessment(report)
    return report


def _project_assessment(report):
    """Keep the v2 decision flat. Entry metadata and citations belong to the journal."""
    last = next((entry for entry in reversed(report["entries"]) if entry["kind"] == "assessment"), None)
    current = last is not None and last["revision"] == report["revision"]
    report["assessment_current"] = current
    report["decision"] = None
    if current:
        content = {key: value for key, value in last["content"].items() if key not in {"content", "references"}}
        report["decision"] = {**content, "author": last["author"], "entry_id": last["id"]}


def _refresh(report):
    _project_assessment(report)
    events = report["queries"]
    reads = report.get("read_events", [])
    tavily_events = []
    for event in events:
        if "attempts" in event:
            tavily_events.extend(attempt for attempt in event["attempts"] if attempt["provider"] == "tavily")
        elif event["provider"] == "tavily":
            tavily_events.append(event)
    report["budget_used"] = {
        "queries": sum(event["status"] != "deferred" for event in events),
        "deferred_queries": sum(event["status"] == "deferred" for event in events),
        "elapsed_seconds": round(sum(event.get("seconds", 0) for event in events), 3),
        "http_requests": sum(event["http_requests"] for event in events)
        if all("http_requests" in event for event in events) else None,
        "provider_cost": None if events else 0,
        "reads": len(reads),
        "read_http_requests": sum(receipt["http_requests"] for receipt in reads)
        if all(type(receipt.get("http_requests")) is int for receipt in reads) else None,
        "scope": "Shop Search provider calls only; external AI tool usage is not measured here.",
    }
    if tavily_events:
        report["budget_used"]["tavily_credits"] = (
            sum(event.get("credits", event.get("provider_credits")) for event in tavily_events)
            if all(type(event.get("credits", event.get("provider_credits"))) is int for event in tavily_events)
            else None
        )
    report["next_action"] = NEXT_ACTION
    report["updated_at"] = _utc_now()


def _checkpoint(report, state_dir):
    _refresh(report)
    _atomic_write(state_dir / f"{report['run_id']}.json", report)
    _atomic_write(state_dir / "latest.json", report["run_id"])


def _execute_pending(report, state_dir, configured, batch_limit):
    if not report["pending_queries"]:
        report["stop_reason"] = "awaiting_agent"
        _checkpoint(report, state_dir)
        return report
    if configured is None or isinstance(configured, OfflineProvider):
        report["stop_reason"] = "provider_unconfigured"
        _checkpoint(report, state_dir)
        return report
    budget = report["request"]["budget"]
    report.pop("retry_at", None)
    errors = False
    calls = 0
    # Leave unavailable selections queued in their original order. An independent
    # query on another route can still run, even after a pinned route returns 429.
    pending = report["pending_queries"]
    paused = set()
    index = 0
    while index < len(pending):
        used = report["budget_used"]
        if used["queries"] >= budget["max_queries"]:
            report["stop_reason"] = "query_budget"
            break
        if used["elapsed_seconds"] >= budget["max_seconds"]:
            report["stop_reason"] = "time_budget"
            break
        if batch_limit is not None and calls >= batch_limit:
            report["stop_reason"] = "batch_limit"
            break
        options = {"market": report["request"]["market"], "limit": budget["result_limit"]}
        if (http_limit := budget.get("max_http_requests")) is not None:
            actual = used["http_requests"]
            if actual is None:
                report["stop_reason"] = "http_budget_unknown"
                break
            if actual >= http_limit:
                report["stop_reason"] = "http_budget"
                break
            options["attempt_budget"] = http_limit - actual
        queued = pending[index]
        query_fields = {"query": queued} if isinstance(queued, str) else queued
        requested = query_fields.get("provider")
        provider = provider_for_query(configured, requested)
        if provider is None or provider.name in paused:
            index += 1
            continue
        pending.pop(index)
        report["revision"] += 1
        event = {"id": "q-" + uuid4().hex, **query_fields, "provider": provider.name,
                 "at": _utc_now(), "status": "in_progress", "results": 0, "seconds": 0}
        if requested is not None:
            event["requested_provider"] = requested
        report["queries"].append(event)
        report["stop_reason"] = "in_progress"
        # A killed request stays visible and consumes a query; never silently retry it.
        _checkpoint(report, state_dir)
        before = getattr(provider, "requests_made", None)
        started = time.monotonic()
        if hasattr(provider, "max_http_attempts"):
            options["deadline"] = started + budget["max_seconds"] - used["elapsed_seconds"]
        calls += 1
        try:
            results = provider.search(query_fields["query"], **options)
            for response in results:
                report["leads"].append({"provider": provider.name, **response,
                                        "id": "l-" + uuid4().hex, "query_id": event["id"]})
            event.update(status="results" if results else "empty", results=len(results))
        except ProviderError as exc:
            event.update(status="error", error=str(exc))
            errors = True
            if isinstance(exc, ProviderBudgetExhausted):
                pending.insert(index, queued)
                report["stop_reason"] = (
                    "http_budget" if "attempt_budget" in options and
                    getattr(provider, "requests_made", 0) - before >= options["attempt_budget"]
                    else "time_budget"
                )
                event["status"] = "deferred"
                break
            if isinstance(exc, ProviderUnavailable):
                retry_at = getattr(exc, "retry_at", None)
                if retry_at is not None and getattr(exc, "retryable", True):
                    pending.insert(index, queued)
                    index += 1
                    report["stop_reason"] = "provider_cooldown"
                    report["retry_at"] = min(retry_at, report.get("retry_at", retry_at))
                    event.update(status="deferred", retry_at=retry_at)
                else:
                    # Leave the failed query in the log. Repeating it requires
                    # a new explicit request after the operator fixes access.
                    report["stop_reason"] = "provider_unavailable"
                paused.add(provider.name)
        finally:
            event["seconds"] = round(time.monotonic() - started, 3)
            after = getattr(provider, "requests_made", None)
            if type(before) is int and type(after) is int:
                event["http_requests"] = after - before
            if provider.name == "tavily":
                event["provider_credits"] = getattr(provider, "last_credits", None)
            if attempts := getattr(provider, "last_attempts", []):
                event["attempts"] = [attempt.copy() for attempt in attempts]
            if actual_provider := getattr(provider, "last_provider", None):
                event["result_provider"] = actual_provider
            if unavailable := getattr(provider, "last_unresponsive_engines", []):
                event["unresponsive_engines"] = list(unavailable)
            _checkpoint(report, state_dir)
    else:
        if "retry_at" in report:
            report["stop_reason"] = "provider_cooldown"
        elif paused:
            report["stop_reason"] = "provider_unavailable"
        elif pending:
            report["stop_reason"] = "provider_unconfigured"
        else:
            report["stop_reason"] = "provider_errors" if errors else "awaiting_agent"
    _checkpoint(report, state_dir)
    return report


def search(request: dict, *, state_dir: Path, provider: SearchProvider | None = None) -> dict:
    """Start an empty research journal. The AI chooses all subsequent work."""
    state_dir = Path(state_dir)
    now = _utc_now()
    report = {
        "schema_version": SCHEMA_VERSION, "run_id": uuid4().hex,
        "created_at": now, "revision": 0,
        "request": normalize_request(request),
        "entries": [], "queries": [], "leads": [], "pending_queries": [],
        "stop_reason": "awaiting_agent",
    }
    with _state_lock(state_dir):
        _checkpoint(report, state_dir)
    return report


def resume(run_id: str, *, state_dir: Path, provider: SearchProvider | None = None,
           entries: list | None = None, queries: list | None = None, extra_queries: int = 0,
           batch_limit: int | None = None) -> dict:
    """Append AI records, then run only queries explicitly requested by the AI."""
    state_dir = Path(state_dir)
    if type(extra_queries) is not int or not 0 <= extra_queries <= 100:
        raise ValueError("extra_queries must be an integer between 0 and 100")
    with _state_lock(state_dir):
        report = load(run_id, state_dir=state_dir)
        query_ids = [event["id"] for event in report["queries"]] + [lead["id"] for lead in report["leads"]]
        incoming = normalize_entries(entries if entries is not None else [], report["entries"], query_ids)
        requested = normalize_queries(queries if queries is not None else [])
        if len(report["pending_queries"]) + len(requested) > 1000:
            raise ValueError("At most 1000 queries can be pending")
        increased_budget = report["request"]["budget"]["max_queries"] + extra_queries
        if increased_budget > 1000:
            raise ValueError("The optional provider query budget cannot exceed 1000")
        # All input checks finish before any saved state is changed.
        report["request"]["budget"]["max_queries"] = increased_budget
        for entry in incoming:
            report["revision"] += 1
            report["entries"].append({**entry, "recorded_at": _utc_now(), "revision": report["revision"]})
        if requested:
            report["revision"] += len(requested)
            report["pending_queries"].extend(requested)
        _checkpoint(report, state_dir)
        if incoming and not requested:
            # Recording AI findings is not a request to run queued searches.
            # The AI may stop with explicit gaps even when a plan remains unfinished.
            report["stop_reason"] = "awaiting_agent"
            _checkpoint(report, state_dir)
            return report
        return _execute_pending(report, state_dir, provider, batch_limit)


def read_for_run(run_id: str, url: str, *, state_dir: Path) -> dict:
    """Read a public source and attach the tool receipt to the same research run."""
    from .reader import read_source

    url = string(url, "url", 4096)
    state_dir = Path(state_dir)
    with _state_lock(state_dir):
        report = load(run_id, state_dir=state_dir)
        budget = report["request"]["budget"]
        receipts = report.setdefault("read_events", [])
        limit = budget.get("max_reads", {"quick": 8, "standard": 24, "deep": 48}[report["request"]["depth"]])
        if len(receipts) >= limit:
            return {"status": "read_budget", "run_id": report["run_id"], "source_id": None,
                    "error": "The source read budget for this run is exhausted."}
        cooldown = state_dir / ".reader-cooldown.json"
        if cooldown.is_file():
            retry_at = json.loads(cooldown.read_text(encoding="utf-8"))
            if datetime.fromisoformat(retry_at) > datetime.now(UTC):
                return {"status": "rate_limited", "provider": "jina-reader", "run_id": report["run_id"],
                        "source_id": None, "retry_at": retry_at,
                        "error": "The source reader is cooling down. Resume after retry_at."}
        entry_id = "read-" + uuid4().hex
        receipt = {"id": entry_id, "status": "in_progress", "at": _utc_now()}
        receipts.append(receipt)
        _checkpoint(report, state_dir)
        result = read_source(url)
        receipt.update(status=result["status"], provider=result["provider"],
                       http_status=result.get("http_status"), http_requests=result.get("http_requests"))
        if result["status"] == "rate_limited" and (retry_at := result.get("retry_at")):
            _atomic_write(cooldown, retry_at)
            receipt["retry_at"] = retry_at
        if result["status"] == "invalid_url":
            _checkpoint(report, state_dir)
            return {**result, "run_id": report["run_id"], "source_id": None}
        matches = [lead["id"] for lead in report["leads"] if lead["url"] == url]
        report["revision"] += 1
        report["entries"].append({
            "id": entry_id, "kind": "source", "author": f"shop-search/{result['provider']}",
            "content": result, "references": matches[:1], "recorded_at": _utc_now(),
            "revision": report["revision"],
        })
        _checkpoint(report, state_dir)
        return {**result, "run_id": report["run_id"], "source_id": entry_id}


def audit(run_id: str, *, state_dir: Path) -> dict:
    """Report storage checks only. This is not a reasonableness evaluation."""
    report = load(run_id, state_dir=state_dir)
    known = {event["id"] for event in report["queries"]} | {lead["id"] for lead in report["leads"]}
    invalid = []
    duplicates = []
    for entry in report["entries"]:
        if entry["id"] in known:
            duplicates.append(entry["id"])
        invalid.extend(reference for reference in entry["references"] if reference not in known)
        known.add(entry["id"])
    return {
        "run_id": report["run_id"], "schema_version": SCHEMA_VERSION, "revision": report["revision"],
        "entry_count": len(report["entries"]), "query_count": len(report["queries"]),
        "lead_count": len(report["leads"]), "pending_query_count": len(report["pending_queries"]),
        "assessment_current": report["assessment_current"],
        "decision_author": report["decision"]["author"] if report["decision"] else None,
        "checks": {"duplicate_ids": duplicates, "unknown_references": invalid},
        "limitation": "Structural checks only. The AI must evaluate search quality, evidence and recommendation reasonableness.",
    }
