"""Small DocETL adapter: selected whole threads -> anchored relation candidates.

This checks source identity and references, never whether an inference is true.
It neither publishes claims nor changes the reading coverage ledger.
"""

import argparse
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "20261217_corpus_tools"))
from bridge import bind_anchor, by_source, export_threads, read_threads


def digest(value):
    return hashlib.sha256(json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode()).hexdigest()


def nonempty(value, name):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name}: expected nonempty text")
    return value


def pack(threads, selected, question, bundle_id, max_chars=100000):
    nonempty(question, "question")
    nonempty(bundle_id, "bundle_id")
    if not selected or len(selected) != len(set(selected)):
        raise ValueError("supply one or more unique article IDs")
    rows = export_threads(threads, selected)
    chars = sum(len(p["title"] or "") + len(p["text"] or "")
                for row in rows for p in row["parts"])
    if chars > max_chars:
        raise ValueError(f"{chars} source characters exceed {max_chars}; split the bundle explicitly")
    value = {"bundle_id": bundle_id, "question": question, "threads": rows}
    return [{**value, "input_sha": digest(value)}]


def bind(threads, inputs, outputs):
    if not isinstance(inputs, list) or not isinstance(outputs, list):
        raise ValueError("inputs and outputs must be arrays")
    expected = {r["bundle_id"]: r for r in inputs}
    observed = {r["bundle_id"]: r for r in outputs}
    if len(expected) != len(inputs) or len(observed) != len(outputs) or expected.keys() != observed.keys():
        raise ValueError("duplicate or mismatched bundle IDs")
    result = []
    for bid, original in expected.items():
        spec = {k: original[k] for k in ("bundle_id", "question", "threads")}
        if original["input_sha"] != digest(spec):
            raise ValueError("input digest mismatch")
        selected = by_source(original["threads"])
        if original["threads"] != export_threads(threads, selected):
            raise ValueError("bundle differs from frozen whole threads")
        row = observed[bid]
        if "findings" in row or "process" in row:
            raise ValueError("legacy first-read output must be preserved separately, not mixed into relations")
        if row["input_sha"] != original["input_sha"]:
            raise ValueError("output belongs to another input")
        for key in ("threads", "question"):
            if key in row and row[key] != original[key]:
                raise ValueError(f"output changed input {key}")
        for key in ("claims", "evidence", "search_requests", "open_questions"):
            if not isinstance(row[key], list):
                raise ValueError(f"{key}: expected array (empty allowed)")
        for question in row["open_questions"]:
            nonempty(question, "open question")
        documents = by_source([p for t in original["threads"] for p in t["parts"]])
        claims = {}
        for claim in row["claims"]:
            cid = nonempty(claim["claim_id"], "claim_id")
            if cid in claims:
                raise ValueError("duplicate claim ID")
            # A local finding is useful without a B measurement or a new action.
            for key in ("statement", "scope", "inference_bridge", "explanation_comparison"):
                nonempty(claim[key], key)
            for key in ("decision_implication", "measurement_proposal"):
                if not isinstance(claim[key], str):
                    raise ValueError(f"{key}: expected text, empty allowed")
            claims[cid] = {**claim, "status": "candidate", "evidence": []}
        seen = set()
        for ref in row["evidence"]:
            cid = ref["claim_id"]
            if cid not in claims or ref["source_id"] not in documents:
                raise ValueError("evidence references an unknown claim or a source outside the bundle")
            if ref["role"] not in ("support", "counter", "context"):
                raise ValueError("unknown evidence role")
            anchor = bind_anchor(ref, documents)
            key = (cid, anchor["source_id"], anchor["field"], anchor["start"], anchor["end"])
            if key in seen:
                raise ValueError("duplicate evidence anchor")
            seen.add(key)
            nonempty(ref["speech_act"], "evidence speech_act")
            claims[cid]["evidence"].append({**ref, **anchor})
        if any(not c["evidence"] for c in claims.values()):
            raise ValueError("claim has no source anchor; keep it as an open question")
        if any(not any(r["role"] == "support" for r in c["evidence"]) for c in claims.values()):
            raise ValueError("claim has no support anchor; keep it as an open question")
        requests = []
        seen_requests = set()
        for request in row["search_requests"]:
            qid = nonempty(request["request_id"], "request_id")
            if qid in seen_requests or (request["claim_id"] != "" and request["claim_id"] not in claims):
                raise ValueError("duplicate request ID or unknown claim")
            seen_requests.add(qid)
            for key in ("question", "would_change", "contrast"):
                nonempty(request[key], key)
            requests.append(request.copy())
        result.append({
            "bundle_id": bid, "input_sha": original["input_sha"],
            "question": original["question"],
            "source_threads": list(selected), "claims": list(claims.values()),
            "search_requests": requests, "open_questions": row["open_questions"],
            "validation_scope": "source bytes and references only; semantic review pending",
        })
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    export = commands.add_parser("pack")
    export.add_argument("source_ids", nargs="+")
    export.add_argument("--question", required=True)
    export.add_argument("--bundle-id", required=True)
    export.add_argument("--max-chars", type=int, default=100000)
    attach = commands.add_parser("bind")
    attach.add_argument("inputs", type=Path)
    attach.add_argument("outputs", type=Path)
    args = parser.parse_args()
    threads, _ = read_threads()
    try:
        if args.command == "pack":
            result = pack(threads, args.source_ids, args.question, args.bundle_id, args.max_chars)
        else:
            result = bind(threads, json.loads(args.inputs.read_text()), json.loads(args.outputs.read_text()))
    except (ValueError, KeyError, TypeError, AttributeError) as error:
        parser.error(str(error))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
