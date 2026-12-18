"""Regression fixtures and full-corpus query replay; zero model/API calls."""

import copy
import json
from pathlib import Path
import sqlite3
import sys

from research_bundle import HERE, bind, pack, read_threads

sys.path.insert(0, str(HERE.parent / "20261212_language_study/tools"))
import corpus
import thread_query


def rejects(inputs, outputs, threads, text):
    try:
        bind(threads, inputs, outputs)
    except (ValueError, KeyError) as error:
        assert text in str(error), str(error)
    else:
        raise AssertionError(f"expected rejection: {text}")


def development_fixture(threads):
    sid = "XH-25F32FE95B"
    inputs = pack(threads, [sid, "ZH-6EE06AADEA"],
                  "哪些条件影响数学本科生把名额、导师意向转成合适的培养机会？", "development-regression")
    claim = {
        "claim_id": "c1", "statement": "本例硕士名额并不意味着导师接受先读硕再决定是否读博。",
        "scope": "XH-25F32FE95B作者自报的所内选拔与联系该老师阶段，不推广到全院。",
        "inference_bridge": "正文同时报告硕士名额、未决定转博与老师劝另找；评论另一机构学硕自述仅限制推广。",
        "explanation_comparison": "导师培养预期不匹配最直接；名额分配仍可能共同作用。另一机构接收不反驳本组预期。",
        "decision_implication": "先核目标组是否接受延期决定，保留允许硕士毕业的路径。",
        "measurement_proposal": "以人×组×届别为单位，分开独立学硕名额、转博意向、导师愿接与机构录取。",
    }
    fixture = [{
        "bundle_id": inputs[0]["bundle_id"], "input_sha": inputs[0]["input_sha"],
        "claims": [claim],
        "evidence": [
            {"claim_id": "c1", "source_id": sid, "field": "text", "role": "support", "speech_act": "作者自述",
             "quote": "我暂时还没有考虑好，想读一读再决定"},
            {"claim_id": "c1", "source_id": sid + ":comment-0025", "field": "text", "role": "context", "speech_act": "评论者另所自述",
             "quote": "最后获得学硕offer"},
        ],
        "search_requests": [{
            "request_id": "q1", "claim_id": "c1", "question": "哪些组允许先读硕再决定？",
            "contrast": "同项目不同导师、独立学硕名额与共用转博培养名额",
            "would_change": "有明确接收及后续培养材料时，修订适用组与确认事项。",
        }],
        "open_questions": ["其他方向的培养与就业路径是否出现不同的选择约束？"],
    }]
    return inputs, fixture


def main():
    threads, _ = read_threads()
    inputs, fixture = development_fixture(threads)
    sid = "XH-25F32FE95B"
    claim = fixture[0]["claims"][0]
    bound = bind(threads, inputs, fixture)
    assert all(bound[0]["claims"][0][k] == v for k, v in claim.items())
    assert [r["role"] for r in bound[0]["claims"][0]["evidence"]] == ["support", "context"]
    assert bound[0]["claims"][0]["evidence"][1]["speech_act"] == "评论者另所自述"
    assert bound[0]["search_requests"] == fixture[0]["search_requests"]
    assert bound[0]["claims"][0]["status"] == "candidate"
    empty = [{**fixture[0], "claims": [], "evidence": [], "search_requests": [
        {**fixture[0]["search_requests"][0], "claim_id": ""}
    ]}]
    assert bind(threads, inputs, empty)[0]["claims"] == []
    rejected = []
    for name, mutate, message in [
        ("invented_quote", lambda r: r[0]["evidence"][0].update(quote="原文不存在的虚构引文"), "absent or ambiguous"),
        ("out_of_bundle_source", lambda r: r[0]["evidence"][0].update(source_id="ZH-CF7E89645F"), "outside the bundle"),
        ("dangling_request", lambda r: r[0]["search_requests"][0].update(claim_id="absent"), "unknown claim"),
        ("duplicate_claim", lambda r: r[0]["claims"].append(copy.deepcopy(r[0]["claims"][0])), "duplicate claim"),
        ("duplicate_anchor", lambda r: r[0]["evidence"].append(copy.deepcopy(r[0]["evidence"][0])), "duplicate evidence"),
        ("wrong_input_version", lambda r: r[0].update(input_sha="wrong"), "another input"),
        ("missing_bundle", lambda r: r.clear(), "mismatched bundle"),
        ("mixed_first_read", lambda r: r[0].update(findings=[]), "preserved separately"),
        ("context_only_claim", lambda r: [a.update(role="context") for a in r[0]["evidence"]], "no support anchor"),
    ]:
        wrong = copy.deepcopy(fixture)
        mutate(wrong)
        rejects(inputs, wrong, threads, message)
        rejected.append(name)
    wrong_input = copy.deepcopy(inputs)
    wrong_input[0]["threads"][0]["parts"][0]["text"] += "changed"
    rejects(wrong_input, fixture, threads, "digest mismatch")
    rejected.append("changed_input_bytes")
    try:
        pack(threads, [sid], "研究培养", "too-long", max_chars=1)
    except ValueError as error:
        assert "split the bundle explicitly" in str(error)
    else:
        raise AssertionError("must not silently truncate")
    rejected.append("silent_truncation")

    with sqlite3.connect(":memory:") as db:
        db.row_factory = sqlite3.Row
        corpus.initialize(db)
        corpus.append(db, corpus.documents())
        counts = corpus.inventory(db)
        queries = []
        for terms in [("读博", "转硕"), ("数学", "就业"), ("实习", "导师"), ("英语", "竞赛")]:
            hits = thread_query.search(db, terms, mask="none")
            queries.append({
                "terms": list(terms), "threads": hits["total_threads"],
                "single_source": hits["single_source_threads"],
                "cross_source_only": hits["cross_source_only_threads"],
                "source_ids": [h["thread_id"] for h in hits["hits"]] if terms[0] == "读博" else [],
            })
        assert queries[0]["threads"] == 6 and queries[0]["cross_source_only"] == 4
    result = {
        "scope": "adapter regression fixtures and full-corpus lexical retrieval; no semantic effect trial",
        "model_calls": 0, "fixture_is_model_output": False,
        "preserved": ["inference_bridge", "explanation_comparison", "measurement_proposal", "evidence_roles", "search_requests"],
        "rejections": rejected, "empty_claims_allowed": True,
        "counts": counts, "queries": queries,
        "holdout_note": "No new holdout claimed; pending coverage is not unseen exposure.",
    }
    destination = HERE / "verification.json"
    destination.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
