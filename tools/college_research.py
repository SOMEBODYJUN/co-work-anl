"""Deterministic control plane for College Analysis research.

This module records source families, exposure, questions, runs and seat
receipts. It never starts a model or a Work subagent. The append-only event
log is the source of truth and the projection can be rebuilt at any time.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import uuid
import re

SCHEMA = 1
CONTROL_DIR = Path("research/college_control")
EVENTS = CONTROL_DIR / "events.jsonl"
SNAPSHOT = CONTROL_DIR / "projection.json"
REASONING_GUIDES = (
    Path("research/knowledge_transfer/06_现实推断操作.md"),
    Path("research/knowledge_transfer/07_Claim判断传承.md"),
)
# Backward-compatible singular name for callers that inspect the control plane.
REASONING_GUIDE = REASONING_GUIDES[0]

SOURCE_STATES = {"pending", "reserved", "reading", "locked", "adjudicated", "consumed", "blocked", "reopened"}
SOURCE_TRANSITIONS = {
    "pending": {"reserved", "blocked"},
    "reserved": {"reading", "blocked", "pending"},
    "reading": {"locked", "blocked", "reserved"},
    "locked": {"adjudicated", "blocked", "reopened"},
    "adjudicated": {"consumed", "reopened", "blocked"},
    "consumed": {"reopened"},
    "blocked": {"pending", "reopened"},
    "reopened": {"reading", "blocked", "reserved"},
}
QUESTION_STATES = {"open", "framed", "searching", "measured", "adjudicating", "adopted", "conditional", "parked", "rejected", "reopened"}
QUESTION_TRANSITIONS = {
    "open": {"framed", "parked", "rejected"},
    "framed": {"searching", "parked", "rejected"},
    "searching": {"measured", "adjudicating", "parked", "reopened"},
    "measured": {"adjudicating", "searching", "parked", "reopened"},
    "adjudicating": {"adopted", "conditional", "parked", "reopened"},
    "adopted": {"reopened", "parked"},
    "conditional": {"adjudicating", "reopened", "parked"},
    "parked": {"reopened", "framed"},
    "rejected": {"reopened"},
    "reopened": {"framed", "searching", "parked"},
}
RUN_STATES = {"planned", "active", "closed", "failed"}
RUN_TRANSITIONS = {
    "planned": {"active", "closed", "failed"},
    "active": {"closed", "failed"},
    "closed": set(),
    "failed": {"planned", "active"},
}


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def stable_digest(value: object) -> str:
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()


def require_text(value: object, name: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} must be a non-empty string")
    return value


def require_id(value: object, name: str) -> str:
    value = require_text(value, name)
    if any(ch in value for ch in "\r\n") or len(value) > 200:
        raise ValueError(f"{name} is not a stable ID")
    return value


def require_sha(value: object, name: str) -> str:
    value = require_text(value, name)
    if not re.fullmatch(r"[0-9a-f]{64}", value):
        raise ValueError(f"{name} must be a lowercase SHA-256")
    return value


def require_list(value: object, name: str, *, allow_empty: bool = True) -> list:
    if not isinstance(value, list) or (not allow_empty and not value):
        raise ValueError(f"{name} must be a list")
    return value


def _git_head(root: Path) -> str | None:
    try:
        result = subprocess.run(["git", "rev-parse", "HEAD"], cwd=root, capture_output=True, text=True, check=False, timeout=10)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return result.stdout.strip() if result.returncode == 0 else None


def _read_json(path: Path) -> object:
    return json.loads(path.read_text(encoding="utf-8"))


def _write_json(path: Path, value: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(f".{path.name}.{uuid.uuid4().hex}.tmp")
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


def _event_digest(event_without_hash: dict) -> str:
    return stable_digest(event_without_hash)


@dataclass
class ControlPlane:
    root: Path
    actor: str = "main"

    @property
    def events_path(self) -> Path:
        return self.root / EVENTS

    @property
    def snapshot_path(self) -> Path:
        return self.root / SNAPSHOT

    def _events(self) -> list[dict]:
        path = self.events_path
        if not path.exists():
            return []
        rows = []
        previous = "GENESIS"
        expected_seq = 1
        for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            try:
                event = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"invalid event JSON at line {line_number}") from exc
            required = {"schema", "event_id", "seq", "event_type", "entity_type", "entity_id", "occurred_at", "actor", "payload", "prev_sha256", "sha256"}
            if set(event) != required:
                raise ValueError(f"event fields mismatch at line {line_number}")
            if event["schema"] != SCHEMA or event["seq"] != expected_seq or event["prev_sha256"] != previous:
                raise ValueError(f"event chain mismatch at line {line_number}")
            unsigned = {k: event[k] for k in event if k != "sha256"}
            if event["sha256"] != _event_digest(unsigned):
                raise ValueError(f"event digest mismatch at line {line_number}")
            rows.append(event)
            previous = event["sha256"]
            expected_seq += 1
        return rows

    def append(self, event_type: str, entity_type: str, entity_id: str, payload: dict) -> dict:
        require_text(event_type, "event_type")
        require_text(entity_type, "entity_type")
        require_id(entity_id, "entity_id")
        if not isinstance(payload, dict):
            raise ValueError("payload must be an object")
        events = self._events()
        previous = events[-1]["sha256"] if events else "GENESIS"
        unsigned = {
            "schema": SCHEMA,
            "event_id": str(uuid.uuid4()),
            "seq": len(events) + 1,
            "event_type": event_type,
            "entity_type": entity_type,
            "entity_id": entity_id,
            "occurred_at": utc_now(),
            "actor": self.actor,
            "payload": payload,
            "prev_sha256": previous,
        }
        event = {**unsigned, "sha256": _event_digest(unsigned)}
        # Reject invalid changes before they can poison the append-only log.
        self._apply(self.rebuild(), event)
        self.events_path.parent.mkdir(parents=True, exist_ok=True)
        with self.events_path.open("a", encoding="utf-8") as stream:
            stream.write(json.dumps(event, ensure_ascii=False, sort_keys=True) + "\n")
        self.rebuild()
        return event

    def rebuild(self) -> dict:
        events = self._events()
        projection = {
            "schema": SCHEMA,
            "generated_at": utc_now(),
            "last_event_sha256": events[-1]["sha256"] if events else "GENESIS",
            "sources": {},
            "exposures": {},
            "questions": {},
            "runs": {},
        }
        for event in events:
            self._apply(projection, event)
        _write_json(self.snapshot_path, projection)
        return projection

    def projection(self) -> dict:
        if not self.snapshot_path.exists():
            return self.rebuild()
        projection = _read_json(self.snapshot_path)
        if projection.get("last_event_sha256") != (self._events()[-1]["sha256"] if self._events() else "GENESIS"):
            return self.rebuild()
        return projection

    def _apply(self, p: dict, event: dict) -> None:
        kind, entity = event["event_type"], event["entity_id"]
        data = event["payload"]
        if kind == "source.created":
            if entity in p["sources"]:
                raise ValueError(f"duplicate source family {entity}")
            source_ids = require_list(data.get("source_ids"), "source_ids", allow_empty=False)
            if len(source_ids) != len(set(source_ids)):
                raise ValueError(f"duplicate source ID in {entity}")
            p["sources"][entity] = {
                "family_id": entity, "source_ids": source_ids,
                "state": "pending", "metadata": data.get("metadata", {}),
                "created_event": event["event_id"], "last_event": event["event_id"],
            }
        elif kind == "source.transition":
            row = p["sources"].get(entity)
            if row is None:
                raise ValueError(f"unknown source family {entity}")
            target = require_text(data.get("to"), "to")
            if target not in SOURCE_STATES or target not in SOURCE_TRANSITIONS[row["state"]]:
                raise ValueError(f"invalid source transition {row['state']} -> {target}")
            row["state"] = target; row["transition_reason"] = require_text(data.get("reason"), "reason"); row["last_event"] = event["event_id"]
        elif kind == "exposure.record":
            family = p["sources"].get(entity)
            if family is None:
                raise ValueError(f"unknown source family {entity}")
            source_id = require_id(data.get("source_id"), "source_id")
            if source_id not in family["source_ids"]:
                raise ValueError(f"source {source_id} is outside family {entity}")
            row = {**data, "family_id": entity, "event_id": event["event_id"]}
            p["exposures"].setdefault(entity, []).append(row)
        elif kind == "question.created":
            if entity in p["questions"]:
                raise ValueError(f"duplicate question {entity}")
            require_text(data.get("question") or data.get("decision_endpoint"), "question")
            for field in ("decision_endpoint", "current_judgment", "scope"):
                if data.get(field) is not None:
                    require_text(data[field], field)
            p["questions"][entity] = {
                "question_id": entity, **data, "state": "open",
                "created_event": event["event_id"], "last_event": event["event_id"],
            }
        elif kind == "question.transition":
            row = p["questions"].get(entity)
            if row is None:
                raise ValueError(f"unknown question {entity}")
            target = require_text(data.get("to"), "to")
            if target not in QUESTION_STATES or target not in QUESTION_TRANSITIONS[row["state"]]:
                raise ValueError(f"invalid question transition {row['state']} -> {target}")
            if target == "framed":
                require_text(row.get("scope"), "framed question scope")
            row["state"] = target; row["transition_reason"] = require_text(data.get("reason"), "reason"); row["last_event"] = event["event_id"]
        elif kind == "question.updated":
            row = p["questions"].get(entity)
            if row is None:
                raise ValueError(f"unknown question {entity}")
            if row["state"] not in {"open", "reopened"}:
                raise ValueError("reopen the question before revising it")
            if not data or set(data) - {"question", "decision_endpoint", "current_judgment", "scope"}:
                raise ValueError("question update needs question, decision_endpoint, current_judgment or scope")
            for field, value in data.items():
                require_text(value, field)
            row.update(data); row["last_event"] = event["event_id"]
        elif kind == "run.created":
            if entity in p["runs"]:
                raise ValueError(f"duplicate run {entity}")
            p["runs"][entity] = {"run_id": entity, **data, "state": "planned", "seat_plan": data.get("seats", []), "seats": {}, "created_event": event["event_id"], "last_event": event["event_id"]}
        elif kind == "run.transition":
            row = p["runs"].get(entity)
            if row is None:
                raise ValueError(f"unknown run {entity}")
            target = require_text(data.get("to"), "to")
            if target not in RUN_STATES or target not in RUN_TRANSITIONS[row["state"]]:
                raise ValueError(f"invalid run transition {row['state']} -> {target}")
            row["state"] = target; row["transition_reason"] = require_text(data.get("reason"), "reason"); row["last_event"] = event["event_id"]
        elif kind == "run.seat_recorded":
            row = p["runs"].get(entity)
            if row is None:
                raise ValueError(f"unknown run {entity}")
            seat = require_id(data.get("seat"), "seat")
            row["seats"][seat] = {**data, "event_id": event["event_id"]}; row["last_event"] = event["event_id"]
        else:
            raise ValueError(f"unknown event type {kind}")

    def source_create(self, family_id: str, source_ids: list[str], metadata: dict | None = None) -> dict:
        return self.append("source.created", "source_family", require_id(family_id, "family_id"), {"source_ids": source_ids, "metadata": metadata or {}})

    def source_transition(self, family_id: str, target: str, reason: str) -> dict:
        row = self.projection()["sources"].get(family_id)
        if row is None:
            raise ValueError(f"unknown source family {family_id}")
        return self.append("source.transition", "source_family", family_id, {"to": target, "reason": reason})

    def exposure_record(self, family_id: str, source_id: str, kind: str, reason: str, *, evidence_ref: str = "") -> dict:
        return self.append("exposure.record", "source_family", family_id, {"source_id": source_id, "kind": kind, "reason": reason, "evidence_ref": evidence_ref, "known_exposure": True})

    def question_create(self, question_id: str, decision_endpoint: str | None = None, current_judgment: str | None = None, scope: str | None = None, *, question: str | None = None, origin: str = "source", alternatives: list[str] | None = None, budget: dict | None = None) -> dict:
        return self.append("question.created", "question", require_id(question_id, "question_id"), {"question": question or decision_endpoint, "origin": origin, "decision_endpoint": decision_endpoint, "current_judgment": current_judgment, "scope": scope, "alternatives": alternatives or [], "search_budget": budget or {}})

    def question_update(self, question_id: str, **fields: str) -> dict:
        return self.append("question.updated", "question", require_id(question_id, "question_id"), fields)

    def transition(self, entity_type: str, entity_id: str, target: str, reason: str) -> dict:
        if entity_type == "source_family":
            return self.source_transition(entity_id, target, reason)
        if entity_type == "question":
            if entity_id not in self.projection()["questions"]:
                raise ValueError(f"unknown question {entity_id}")
            return self.append("question.transition", "question", entity_id, {"to": target, "reason": reason})
        if entity_type == "run":
            if entity_id not in self.projection()["runs"]:
                raise ValueError(f"unknown run {entity_id}")
            return self.append("run.transition", "run", entity_id, {"to": target, "reason": reason})
        raise ValueError("entity_type must be source_family, question, or run")


def load_manifest(root: Path, path: str | Path) -> dict:
    manifest_path = Path(path)
    if not manifest_path.is_absolute():
        manifest_path = root / manifest_path
    data = _read_json(manifest_path)
    if not isinstance(data, dict) or data.get("schema") != SCHEMA:
        raise ValueError("manifest schema must be 1")
    for field in ("run_id", "purpose", "source_family_ids", "allowed_evidence", "method", "budget", "seats", "repo_head", "repo_branch"):
        if field not in data:
            raise ValueError(f"manifest missing {field}")
    require_id(data["run_id"], "run_id")
    if not isinstance(data["repo_head"], str) or not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", data["repo_head"]):
        raise ValueError("repo_head must be a full Git object ID")
    mode = data.get("mode", "question")
    if mode not in {"question", "discovery"}:
        raise ValueError("mode must be question or discovery")
    if mode == "question" or data.get("question_id") is not None:
        require_id(data.get("question_id"), "question_id")
    if mode == "discovery":
        require_text(data.get("research_goal"), "research_goal")
    require_text(data["repo_branch"], "repo_branch")
    if data["purpose"] not in {"development", "validation"}:
        raise ValueError("purpose must be development or validation")
    families = require_list(data["source_family_ids"], "source_family_ids", allow_empty=False)
    if len(families) != len(set(families)):
        raise ValueError("duplicate source family")
    require_list(data["allowed_evidence"], "allowed_evidence")
    if not isinstance(data["method"], dict) or not isinstance(data["budget"], dict) or not isinstance(data["seats"], list) or not data["seats"]:
        raise ValueError("method, budget and seats have wrong type")
    if any(not isinstance(s, dict) or not require_text(s.get("role"), "seat.role") for s in data["seats"]):
        raise ValueError("each seat needs a role")
    return data


def verify_manifest(root: Path, manifest: dict, projection: dict) -> dict:
    mode = manifest.get("mode", "question")
    question_id = manifest.get("question_id")
    if mode not in {"question", "discovery"}:
        raise ValueError("mode must be question or discovery")
    if mode == "discovery":
        require_text(manifest.get("research_goal"), "research_goal")
    if mode == "question" or question_id is not None:
        require_id(question_id, "question_id")
    if (mode == "question" or question_id is not None) and question_id not in projection["questions"]:
        raise ValueError("manifest question is not registered")
    missing = [fid for fid in manifest["source_family_ids"] if fid not in projection["sources"]]
    if missing:
        raise ValueError("manifest has unknown source families: " + ",".join(missing))
    if manifest["purpose"] == "validation":
        exposed = [fid for fid in manifest["source_family_ids"] if projection["exposures"].get(fid)]
        if exposed:
            raise ValueError("validation run contains known exposed source families: " + ",".join(exposed))
        blocked = [fid for fid in manifest["source_family_ids"] if projection["sources"][fid]["state"] == "blocked"]
        if blocked:
            raise ValueError("validation run contains blocked source families: " + ",".join(blocked))
    return {"valid": True, "run_id": manifest["run_id"], "question_id": question_id, "mode": mode, "families": manifest["source_family_ids"], "head": manifest.get("repo_head") or _git_head(root), "purpose": manifest["purpose"]}


def validate_a(data: dict) -> dict:
    if not isinstance(data, dict) or data.get("schema") != SCHEMA or data.get("kind") != "a_read":
        raise ValueError("A artifact must have schema 1 and kind a_read")
    require_text(data.get("run_id"), "run_id"); require_text(data.get("source_family_id"), "source_family_id"); require_text(data.get("current_judgment") or data.get("reading_summary"), "current_judgment or reading_summary"); require_text(data.get("scope"), "scope")
    claims = require_list(data.get("claims"), "claims")
    for claim in claims:
        if not isinstance(claim, dict): raise ValueError("claim must be object")
        for field in ("claim_id", "statement", "scope", "inference_bridge", "would_change", "uncertainty"):
            require_text(claim.get(field), "claim." + field)
        # A supported local finding can precede a usable student recommendation.
        if claim.get("decision_implication") is not None:
            require_text(claim["decision_implication"], "claim.decision_implication")
        for field in ("alternatives", "counterevidence"):
            require_list(claim.get(field), "claim." + field)
        evidence = require_list(claim.get("evidence"), "claim.evidence", allow_empty=False)
        if any(not isinstance(row, dict) for row in evidence):
            raise ValueError("claim evidence rows must be objects")
        if not any(row.get("role") == "support" for row in evidence):
            raise ValueError("claim needs a support evidence row")
        for row in evidence:
            for field in ("source_id", "field", "quote", "role", "speech_act"):
                require_text(row.get(field), "evidence." + field)
    return {"valid": True, "kind": "a_read", "claims": len(claims)}


def validate_search(data: dict) -> dict:
    if not isinstance(data, dict) or data.get("schema") != SCHEMA or data.get("kind") != "search":
        raise ValueError("search artifact must have schema 1 and kind search")
    require_text(data.get("question_id"), "question_id")
    requests = require_list(data.get("requests"), "requests")
    for req in requests:
        for field in ("request_id", "question", "contrast", "would_change"):
            require_text(req.get(field), "request." + field)
        hits = require_list(req.get("hits"), "request.hits")
        for hit in hits:
            for field in ("source_id", "disposition"):
                require_text(hit.get(field), "hit." + field)
            if hit["disposition"] not in {"support", "counter", "context", "irrelevant", "unread"}:
                raise ValueError("invalid hit disposition")
    return {"valid": True, "kind": "search", "requests": len(requests)}


def validate_b(data: dict) -> dict:
    if not isinstance(data, dict) or data.get("schema") != SCHEMA or data.get("kind") != "b_measurement":
        raise ValueError("B artifact must have schema 1 and kind b_measurement")
    for field in ("measurement_request_id", "dictionary_version", "unit_definition", "denominator", "time_window"):
        require_text(data.get(field), field)
    results = require_list(data.get("results"), "results")
    for row in results:
        if not isinstance(row, dict): raise ValueError("B result must be object")
        for field in ("unit_id", "value_status", "missing_reason", "evidence_ids"):
            if field not in row: raise ValueError("B result missing " + field)
        if row["value_status"] not in {"observed", "range", "unknown", "not_applicable"}:
            raise ValueError("invalid B value_status")
        require_list(row["evidence_ids"], "evidence_ids")
        if row["value_status"] == "unknown" and not str(row["missing_reason"]).strip():
            raise ValueError("unknown B result needs missing_reason")
    return {"valid": True, "kind": "b_measurement", "results": len(results)}


def validate_consumer(data: dict) -> dict:
    if not isinstance(data, dict) or data.get("schema") != SCHEMA or data.get("kind") != "consumer_diff":
        raise ValueError("consumer artifact must have schema 1 and kind consumer_diff")
    for field in ("consumer_id", "claim_revision", "before", "after", "consumed", "verification"):
        if field not in data: raise ValueError("consumer artifact missing " + field)
    if data["consumed"] is not True:
        raise ValueError("consumer must explicitly report consumed=true")
    require_text(data["verification"], "verification")
    return {"valid": True, "kind": "consumer_diff", "consumer_id": data["consumer_id"]}


def reasoning_context(root: Path) -> dict:
    parts=[]; records=[]
    for relative in REASONING_GUIDES:
        path=root / relative
        body=path.read_text(encoding="utf-8")
        require_text(body, "shared reasoning context")
        parts.append(f"\n===== {relative.as_posix()} =====\n{body.rstrip()}\n")
        records.append({"path":relative.as_posix(),"sha256":hashlib.sha256(body.encode("utf-8")).hexdigest()})
    combined="".join(parts).lstrip("\n")
    return {"paths":[x["path"] for x in records],"sources":records,
            "sha256": hashlib.sha256(combined.encode("utf-8")).hexdigest(), "text": combined}


def seat_packet(run: dict, seat: str, questions: dict) -> dict:
    """Common reasoning plus the declared task, without another reader's answer."""
    plans = {row["role"]: row for row in run.get("seat_plan", [])}
    if seat not in plans:
        raise ValueError("seat is not declared in the run manifest")
    context = run.get("reasoning_context")
    if not isinstance(context, dict) or not context.get("text"):
        raise ValueError("run has no saved reasoning context; plan a new version before dispatch")
    if hashlib.sha256(context["text"].encode("utf-8")).hexdigest() != context.get("sha256"):
        raise ValueError("saved reasoning context digest mismatch")
    question = questions.get(run.get("question_id"), {})
    return {
        "schema": SCHEMA, "kind": "research_seat_packet", "run_id": run["run_id"],
        "seat": seat, "task": plans[seat].get("task"),
        "research_goal": run.get("research_goal"), "question_id": run.get("question_id"),
        "question": {key: question[key] for key in ("question", "scope") if key in question},
        "source_family_ids": run["source_family_ids"], "allowed_evidence": run["allowed_evidence"],
        "repo_head": run["repo_head"], "repo_branch": run["repo_branch"],
        "method": run["method"], "budget": run["budget"],
        "reasoning_context": context,
        "isolation": "Read the declared evidence, form your own judgment, and do not read other seats' answers.",
        "receipt": "Report the context SHA with the actual output; this records supplied context, not demonstrated competence.",
    }


def cli(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--actor", default="main")
    sub = parser.add_subparsers(dest="command", required=True)
    source = sub.add_parser("source"); source_sub = source.add_subparsers(dest="action", required=True)
    create = source_sub.add_parser("create"); create.add_argument("family_id"); create.add_argument("source_ids", nargs="+"); create.add_argument("--metadata", default="{}")
    transition = source_sub.add_parser("transition"); transition.add_argument("family_id"); transition.add_argument("to"); transition.add_argument("--reason", required=True)
    exposure = sub.add_parser("exposure"); exposure_sub = exposure.add_subparsers(dest="action", required=True)
    record = exposure_sub.add_parser("record"); record.add_argument("family_id"); record.add_argument("source_id"); record.add_argument("--kind", required=True); record.add_argument("--reason", required=True); record.add_argument("--evidence-ref", default="")
    question = sub.add_parser("question"); question_sub = question.add_subparsers(dest="action", required=True)
    qcreate = question_sub.add_parser("create"); qcreate.add_argument("question_id"); qcreate.add_argument("--question"); qcreate.add_argument("--decision-endpoint"); qcreate.add_argument("--judgment"); qcreate.add_argument("--scope"); qcreate.add_argument("--origin", default="source"); qcreate.add_argument("--alternative", action="append", default=[])
    qtransition = question_sub.add_parser("transition"); qtransition.add_argument("question_id"); qtransition.add_argument("to"); qtransition.add_argument("--reason", required=True)
    qupdate = question_sub.add_parser("update"); qupdate.add_argument("question_id"); qupdate.add_argument("--question"); qupdate.add_argument("--decision-endpoint"); qupdate.add_argument("--judgment"); qupdate.add_argument("--scope")
    run = sub.add_parser("run"); run_sub = run.add_subparsers(dest="action", required=True)
    plan = run_sub.add_parser("plan"); plan.add_argument("manifest")
    verify = run_sub.add_parser("verify-input"); verify.add_argument("manifest")
    rtransition = run_sub.add_parser("transition"); rtransition.add_argument("run_id"); rtransition.add_argument("to"); rtransition.add_argument("--reason", required=True)
    packet = run_sub.add_parser("packet"); packet.add_argument("run_id"); packet.add_argument("seat")
    seat = run_sub.add_parser("record-seat"); seat.add_argument("run_id"); seat.add_argument("seat"); seat.add_argument("--agent-id", required=True); seat.add_argument("--model", required=True); seat.add_argument("--reasoning-effort", required=True); seat.add_argument("--output-sha", required=True); seat.add_argument("--visible", action="append", default=[]); seat.add_argument("--context-sha")
    contract = sub.add_parser("contract"); contract_sub = contract.add_subparsers(dest="kind", required=True)
    for kind in ("a", "search", "b", "consumer"):
        c = contract_sub.add_parser(kind); c.add_argument("path")
    rebuild = sub.add_parser("rebuild")
    show = sub.add_parser("show")
    args = parser.parse_args(argv)
    root = args.root.resolve(); plane = ControlPlane(root, args.actor)
    if args.command == "source":
        if args.action == "create":
            result = plane.source_create(args.family_id, args.source_ids, json.loads(args.metadata))
        else: result = plane.source_transition(args.family_id, args.to, args.reason)
    elif args.command == "exposure":
        result = plane.exposure_record(args.family_id, args.source_id, args.kind, args.reason, evidence_ref=args.evidence_ref)
    elif args.command == "question":
        if args.action == "create": result = plane.question_create(args.question_id, args.decision_endpoint, args.judgment, args.scope, question=args.question, origin=args.origin, alternatives=args.alternative)
        elif args.action == "update":
            fields = {key: val for key, val in {"question": args.question, "decision_endpoint": args.decision_endpoint, "current_judgment": args.judgment, "scope": args.scope}.items() if val is not None}
            result = plane.question_update(args.question_id, **fields)
        else: result = plane.transition("question", args.question_id, args.to, args.reason)
    elif args.command == "run":
        if args.action == "plan":
            manifest = load_manifest(root, args.manifest); result = verify_manifest(root, manifest, plane.projection())
            if manifest["run_id"] in plane.projection()["runs"]:
                raise ValueError("run already exists; preserve it and choose a new run_id")
            result = plane.append("run.created", "run", manifest["run_id"], {**manifest, "manifest_sha256": stable_digest(manifest), "reasoning_context": reasoning_context(root)})
        elif args.action == "verify-input": result = verify_manifest(root, load_manifest(root, args.manifest), plane.projection())
        elif args.action == "transition": result = plane.transition("run", args.run_id, args.to, args.reason)
        elif args.action == "packet":
            projection = plane.projection()
            if args.run_id not in projection["runs"]:
                raise ValueError("unknown run " + args.run_id)
            result = seat_packet(projection["runs"][args.run_id], args.seat, projection["questions"])
        else:
            if args.run_id not in plane.projection()["runs"]: raise ValueError("unknown run " + args.run_id)
            run_row = plane.projection()["runs"][args.run_id]
            declared = {row.get("role") for row in run_row.get("seat_plan", []) if isinstance(row, dict)}
            if declared and args.seat not in declared:
                raise ValueError("seat is not declared in the run manifest")
            context = run_row.get("reasoning_context")
            if context and args.context_sha != context["sha256"]:
                raise ValueError("context-sha must match the reasoning context supplied in the seat packet")
            require_sha(args.output_sha, "output_sha")
            result = plane.append("run.seat_recorded", "run", args.run_id, {"seat": args.seat, "agent_id": args.agent_id, "model": args.model, "reasoning_effort": args.reasoning_effort, "output_sha256": args.output_sha, "visible": args.visible, "reasoning_context_sha256": args.context_sha})
    elif args.command == "contract":
        data = _read_json(root / args.path if not Path(args.path).is_absolute() else Path(args.path))
        result = {"a": validate_a, "search": validate_search, "b": validate_b, "consumer": validate_consumer}[args.kind](data)
    elif args.command == "rebuild": result = plane.rebuild()
    else: result = plane.projection()
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


def main() -> None:
    try:
        raise SystemExit(cli())
    except (ValueError, OSError, json.JSONDecodeError) as exc:
        print("ERROR: " + str(exc), file=sys.stderr)
        raise SystemExit(2)


if __name__ == "__main__":
    main()
