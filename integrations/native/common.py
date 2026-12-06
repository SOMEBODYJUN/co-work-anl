from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile
import sys

from integrations.workbench.exchange import WorkExchange

ROOT = Path(__file__).resolve().parents[2]
UPSTREAM = ROOT / "integrations" / "upstream"


def pinned_commit(tool):
    source = UPSTREAM / tool
    commit = subprocess.check_output(["git", "-C", str(source), "rev-parse", "HEAD"], text=True).strip()
    manifests = json.loads((ROOT / "integrations/manifest.json").read_text())["upstreams"]
    expected = next(item["commit"] for item in manifests if item["name"] == tool)
    if commit != expected or not (source / ".git").exists():
        raise ValueError(f"{tool}: initialize the pinned submodule at {expected}")
    return commit


def attach_context(docs):
    articles = {d["document_id"]: d for d in docs if d["record_type"] == "article"}
    enriched = []
    for d in docs:
        parent_text = ""
        if d["record_type"] == "comment":
            parent = articles.get(d["parent_document_id"])
            parent_text = parent["text"] if parent is not None else d.get("parent_text", (d.get("parent_context") or {}).get("text"))
            if parent_text is None:
                raise ValueError(f"load parent article {d['parent_document_id']} alongside comment {d['document_id']}")
        enriched.append({**d, "parent_text": parent_text})
    return enriched


def revision_for(doc):
    revision = doc.get("semantic_revision")
    if revision is None:
        return None
    if (not isinstance(revision, dict) or set(revision) != {"id", "note"} or
            any(not isinstance(v, str) or not v.strip() for v in revision.values())):
        raise ValueError("semantic_revision requires a nonempty id and a researcher note")
    return revision


def context_text(doc):
    title = doc["source"].get("title", "")
    context = (f"标题：{title}。本单元类型：{doc['record_type']}。"
               + (f"\n以下母文只供理解评论，禁止从母文提取本条证据：\n{doc['parent_text']}" if doc["record_type"] == "comment" else ""))
    revision = revision_for(doc)
    if revision:
        context += f"\n研究者复核要求（{revision['id']}）：{revision['note']}"
    return context


def exchange_for(directory, tool, commit, doc):
    context = {
        "document_id": doc["document_id"],
        "record_type": doc["record_type"],
        "parent_document_id": doc.get("parent_document_id"),
        "text_sha256": hashlib.sha256(doc["text"].encode()).hexdigest(),
        "parent_text_sha256": hashlib.sha256(doc["parent_text"].encode()).hexdigest() if doc["record_type"] == "comment" else None,
    }
    revision = revision_for(doc)
    if revision:
        context["semantic_revision"] = revision
    return WorkExchange(directory, tool, commit, context)


def write_jsonl(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as f:
        try:
            for row in rows:
                f.write(json.dumps(row, ensure_ascii=False, sort_keys=True, allow_nan=False) + "\n")
        except BaseException:
            Path(f.name).unlink(missing_ok=True)
            raise
    os.replace(f.name, path)


def evidence(doc, tool, commit, run_id, index, label, value, quote=None, interval=None):
    """An exact native interval or a unique literal quote can ground an item."""
    text = doc["text"]
    if quote and interval is None and text.count(quote) == 1:
        start = text.index(quote)
        interval = (start, start + len(quote))
    valid = False
    if quote and interval:
        start, end = interval
        valid = isinstance(start, int) and isinstance(end, int) and 0 <= start < end <= len(text) and text[start:end] == quote
    identifier = doc["document_id"]
    row = {
        "schema_version": "college-analyses.result/v1", "run_id": run_id,
        "tool": tool, "document_id": identifier, "label": label, "value": value,
        "status": "review", "evidence_id": f"{identifier}:{tool}:{index:04d}",
        "provenance": {"source_document_id": identifier, "upstream_commit": commit,
                       "record_type": doc["record_type"], "parent_document_id": doc.get("parent_document_id")},
    }
    if valid:
        covered = [s["segment_id"] for s in doc["segments"] if start < s["char_end"] and s["char_start"] < end]
        if not covered:
            raise ValueError(f"{identifier}: exact quote outside source segments")
        row.update(status="ok", evidence_span=quote, char_start=start, char_end=end,
                   segment_id=covered[0], segment_ids=covered)
    elif quote:
        row["unverified_quote"] = quote
    return row


def write_json(path, value):
    write_jsonl(path, [value])


def module_fingerprints(tool, names):
    fingerprints = {}
    for name in names:
        path = Path(sys.modules[name].__file__).resolve()
        if not path.is_relative_to((UPSTREAM / tool).resolve()):
            raise ValueError(f"{name} was loaded from another checkout: {path}")
        fingerprints[path.relative_to(ROOT).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    return fingerprints
