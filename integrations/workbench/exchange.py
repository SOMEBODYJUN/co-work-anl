"""Suspend native model calls for a real GPT turn in the current Work session.

This is a transport boundary, not a model implementation.  It never makes a
network call or invents an answer.  Each request is content addressed and each
answer is immutable, names its author, and binds to the exact request bytes.
Replaying a completed exchange reruns native project code with the answers
already produced by Work GPT; it is explicitly not a fresh model evaluation.
"""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import tempfile
from typing import Any


def canonical_bytes(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")


def digest(value: Any) -> str:
    return hashlib.sha256(canonical_bytes(value)).hexdigest()


def _write_once(path: Path, value: Any) -> None:
    """Publish a fully written immutable object safely with concurrent workers."""
    raw = canonical_bytes(value) + b"\n"
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp = tempfile.mkstemp(prefix=".exchange-", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        try:
            os.link(temp, path)
        except FileExistsError:
            if path.read_bytes() != raw:
                raise ValueError(f"immutable exchange object already exists with different bytes: {path.name}")
    finally:
        Path(temp).unlink(missing_ok=True)


class WorkPending(BaseException):
    """Deliberately escapes native retry loops; no invented answer is returned."""
    def __init__(self, request_id: str, request_path: Path):
        self.request_id = request_id
        self.request_path = Path(request_path)
        super().__init__(f"Work GPT response needed: {request_id} ({request_path})")


class WorkExchange:
    def __init__(self, root_dir: str | Path, namespace: str, upstream_commit: str,
                 context: dict | None = None):
        self.root_dir = Path(root_dir)
        self.namespace = namespace
        self.upstream_commit = upstream_commit
        self.context = context or {}
        self.completed_request_ids: list[str] = []
        if not namespace or not upstream_commit:
            raise ValueError("native namespace and upstream commit are required")

    def complete(self, messages: list[dict] | str, *, task_type: str,
                 response_format: dict | None = None, metadata: dict | None = None) -> str:
        if isinstance(messages, str):
            messages = [{"role": "user", "content": messages}]
        request = {
            "schema_version": "college-analyses.work-request/v1",
            "namespace": self.namespace,
            "upstream_commit": self.upstream_commit,
            "task_type": task_type,
            "messages": messages,
            "response_format": response_format,
            "context": self.context,
            "metadata": metadata or {},
        }
        request_id = digest(request)
        envelope = {"request_id": request_id, "request": request}
        request_path = self.root_dir / "requests" / f"{request_id}.json"
        _write_once(request_path, envelope)
        response_path = self.root_dir / "responses" / f"{request_id}.json"
        if not response_path.is_file():
            raise WorkPending(request_id, request_path)
        response = json.loads(response_path.read_text(encoding="utf-8"))
        _validate_response(envelope, response)
        self.completed_request_ids.append(request_id)
        return response["content"]


def _validate_response(envelope: dict, response: dict) -> None:
    request_id = digest(envelope["request"])
    if envelope.get("request_id") != request_id:
        raise ValueError("request content hash mismatch")
    if response.get("request_id") != request_id or response.get("request_sha256") != request_id:
        raise ValueError("response is not bound to the exact native request")
    if response.get("schema_version") != "college-analyses.work-response/v1":
        raise ValueError("unknown response schema")
    content = response.get("content")
    if not isinstance(content, str) or not content.strip():
        raise ValueError("empty Work GPT response")
    if response.get("content_sha256") != hashlib.sha256(content.encode("utf-8")).hexdigest():
        raise ValueError("response content hash mismatch")
    if response.get("origin") != "current-work-gpt":
        raise ValueError("only actual current Work GPT answers are accepted")
    if not response.get("author") or not response.get("model"):
        raise ValueError("answer must identify the author and declared model")
    schema = envelope["request"].get("response_format")
    if schema:
        if schema.get("type") == "json_schema":
            schema = schema["json_schema"].get("schema", schema["json_schema"])
        if schema.get("type") != "json_object":
            import jsonschema
            jsonschema.validate(json.loads(content), schema)
        else:
            if not isinstance(json.loads(content), dict):
                raise ValueError("native tool requested a JSON object")


def submit(root_dir: str | Path, request_id: str, content: str, *, author: str,
           model: str, reasoning: str = "unspecified", notes: str = "") -> Path:
    root = Path(root_dir)
    if len(request_id) != 64 or any(c not in "0123456789abcdef" for c in request_id):
        raise ValueError("invalid request ID")
    envelope = json.loads((root / "requests" / f"{request_id}.json").read_text(encoding="utf-8"))
    response = {
        "schema_version": "college-analyses.work-response/v1",
        "request_id": request_id,
        "request_sha256": request_id,
        "origin": "current-work-gpt",
        "author": author,
        "model": model,
        "reasoning": reasoning,
        "content": content,
        "content_sha256": hashlib.sha256(content.encode("utf-8")).hexdigest(),
        "notes": notes,
    }
    _validate_response(envelope, response)
    path = root / "responses" / f"{request_id}.json"
    _write_once(path, response)
    return path


def inventory(root_dir: str | Path) -> dict:
    root = Path(root_dir)
    pending, answered, invalid = [], [], []
    namespaces = Counter()
    for path in sorted((root / "requests").glob("*.json")):
        try:
            envelope = json.loads(path.read_text(encoding="utf-8"))
            request_id = envelope["request_id"]
            if request_id != digest(envelope["request"]) or request_id != path.stem:
                raise ValueError("request content or filename hash mismatch")
            namespaces[envelope["request"]["namespace"]] += 1
        except (ValueError, KeyError, TypeError) as exc:
            invalid.append({"request_id": path.stem, "error": str(exc)})
            continue
        response_path = root / "responses" / path.name
        if response_path.exists():
            try:
                _validate_response(envelope, json.loads(response_path.read_text(encoding="utf-8")))
                answered.append(request_id)
            except Exception as exc:
                # Include JSON Schema validation errors in the report. Invalid
                # responses must never disappear behind a crashing status tool.
                invalid.append({"request_id": request_id, "error": str(exc)})
        else:
            pending.append({"request_id": request_id, "namespace": envelope["request"]["namespace"],
                            "task_type": envelope["request"]["task_type"], "path": str(path)})
    orphan_responses = [p.stem for p in (root / "responses").glob("*.json") if not (root / "requests" / p.name).exists()]
    return {"requests": sum(namespaces.values()), "answered": len(answered), "answered_request_ids": answered, "namespaces": dict(namespaces),
            "pending": pending, "invalid": invalid, "orphan_responses": orphan_responses,
            "mode": "current-work-exchange", "external_model_calls": 0}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--exchange", type=Path, required=True)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("status")
    answer = sub.add_parser("submit")
    answer.add_argument("request_id")
    answer.add_argument("--content-file", type=Path, required=True)
    answer.add_argument("--author", required=True)
    answer.add_argument("--model", required=True)
    answer.add_argument("--reasoning", default="unspecified")
    answer.add_argument("--notes", default="")
    args = parser.parse_args()
    if args.action == "status":
        report = inventory(args.exchange)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 1 if report["invalid"] or report["orphan_responses"] else 0
    path = submit(args.exchange, args.request_id, args.content_file.read_text(encoding="utf-8"),
                  author=args.author, model=args.model, reasoning=args.reasoning, notes=args.notes)
    print(json.dumps({"status": "answered", "request_id": args.request_id, "path": str(path)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
