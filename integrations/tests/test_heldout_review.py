"""Protect two distinctions exercised by the frozen, independently read holdout."""
from pathlib import Path
import json

from integrations.workbench.io import read_jsonl


BASE = Path(__file__).resolve().parents[1]
RUN = BASE / "experiments" / "heldout-v1"
UNITS = BASE / "corpus" / "heldout" / "units.jsonl"


def test_missing_text_keeps_each_source_identity_without_borrowed_evidence():
    units = {row["document_id"]: row for row in read_jsonl(UNITS)}
    missing = {uid for uid, row in units.items() if row["text"] == ""}
    assert missing == {"XH-C436ED66D0", "WE-A4683E8400:comment-0001", "WE-A4683E8400:comment-0002"}
    assert {units[uid]["source"]["native_id"] for uid in missing if units[uid]["record_type"] == "comment"} == {
        "5359463596032799", "5359576054236570"
    }
    native = {row["document_id"]: row for row in read_jsonl(RUN / "docetl" / "native.jsonl")}
    assert set(native) == set(units)
    rows = [r for r in read_jsonl(RUN / "docetl" / "results.jsonl") if r["document_id"] in missing]
    assert len(rows) == len(missing)
    assert {row["document_id"] for row in rows} == missing
    request_ids = set()
    for row in rows:
        uid = row["document_id"]
        assert native[uid]["signals"] == []
        assert row["status"] == "review"
        assert {"char_start", "char_end", "evidence_span", "unverified_quote"}.isdisjoint(row)
        rid, = row["provenance"]["work_request_ids"]
        req = json.loads((RUN / "exchange" / "requests" / f"{rid}.json").read_text(encoding="utf-8"))
        assert req["request"]["context"]["document_id"] == uid
        request_ids.add(rid)
    assert len(request_ids) == len(missing)


def test_heldout_comment_questions_remain_attributed_to_the_comment():
    uid = "ZH-DEDF9B5F91:comment-0008"
    comment = next(d for d in read_jsonl(UNITS) if d["document_id"] == uid)
    for stage in ("docetl", "langextract"):
        rows = [r for r in read_jsonl(RUN / stage / "results.jsonl") if r["document_id"] == uid]
        spans = {}
        for r in rows:
            start, end = r["char_start"], r["char_end"]
            assert 0 <= start < end <= len(comment["text"])
            assert r["evidence_span"] == comment["text"][start:end]
            val = r["value"]
            kind = val["kind"] if stage == "docetl" else val["attributes"]["type"]
            spans[r["evidence_span"]] = kind
        assert spans["南科大还能去北大交流嘛？"] == "提问"
        assert spans["竞争激烈吗这个名额？"] == "提问"
