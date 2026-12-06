"""Build, run and verify the real six-project Work research workflow.

Missing model answers produce an explicit pending state (exit 75). A completed
exchange is a replay of actual Work GPT answers, never a fresh model call.
"""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import shutil
import tempfile

from integrations.workbench.cleaning import readable_view
from integrations.workbench.exchange import WorkPending, _validate_response, digest, inventory
from integrations.workbench.io import read_jsonl, sha256, write_json, write_jsonl

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_STUDY = ROOT / "integrations/workbench/study.json"
STAGES = {
    "docetl": "docetl", "langextract": "langextract", "llmcode": "LLMCode",
    "aicoe": "aicoe", "content-analysis": "content-analysis-plugin", "socialscikit": "socialscikit",
}


def load_study(path):
    study = json.loads(Path(path).read_text(encoding="utf-8"))
    documents = read_jsonl(ROOT / study["units"])
    by_id = {d["document_id"]: d for d in documents}
    if len(by_id) != len(documents):
        raise ValueError("duplicate source document IDs")
    native = json.loads((ROOT / study["native_selection"]).read_text(encoding="utf-8"))
    qual = json.loads((ROOT / study["qualitative_selection"]).read_text(encoding="utf-8"))
    selection = {}
    for stage, name in STAGES.items():
        ids = native[stage] if stage in native else qual[name]
        ids = list(by_id) if ids == "all" else ids
        if len(ids) != len(set(ids)) or set(ids) - set(by_id):
            raise ValueError(f"invalid {name} selection")
        selection[stage] = ids
    question_ids = [q["question_id"] for q in study["questions"]]
    article_ids = {uid for uid,doc in by_id.items() if doc["record_type"]=="article"}
    if not question_ids or len(question_ids)!=len(set(question_ids)):
        raise ValueError("empty or duplicate research question IDs")
    if any(not q["parents"] or set(q["parents"])-article_ids for q in study["questions"]):
        raise ValueError("research question references unknown parent article")
    if set(selection["docetl"]) != set(by_id):
        raise ValueError("every admitted source unit must receive semantic reading")
    return study, documents, selection


def import_answers(source, target):
    """Copy immutable real responses. Never overwrite a different object."""
    source, target = Path(source), Path(target)
    retired = source / "superseded.json"
    if retired.is_file() and retired.resolve() != (target/"superseded.json").resolve():
        target.mkdir(parents=True,exist_ok=True)
        existing = target/"superseded.json"
        if existing.is_file() and existing.read_bytes()!=retired.read_bytes():
            raise ValueError("conflicting supersession records in the imported exchange")
        shutil.copyfile(retired,existing)
    for kind in ("requests", "responses"):
        (target / kind).mkdir(parents=True, exist_ok=True)
        for original in sorted((source / kind).glob("*.json")):
            dest = target / kind / original.name
            if dest.exists() and dest.read_bytes() != original.read_bytes():
                raise ValueError(f"conflicting exchange object: {original.name}")
            if not dest.exists():
                shutil.copyfile(original, dest)


def check_sources(documents):
    """Check actual source bytes, original canonical text and parent linkage."""
    original_path = ROOT / "integrations/source/corpus_v3.jsonl"
    from integrations.bridge.normalize import _canonical
    from integrations.corpus.build import PARENT_FIELDS, REGISTRY, article_unit, comment_units

    raw_hash = sha256(original_path)
    articles = {d["document_id"]: d for d in documents if d["record_type"] == "article"}
    raw_parents, published = {}, {}
    registry = json.loads(REGISTRY.read_text())
    with original_path.open(encoding="utf-8-sig", newline="\n") as stream:
        for i, line in enumerate(stream, 1):
            raw = json.loads(line)
            uid, platform = raw["doc_id"], raw["platform"]
            key = (platform, str(raw["native_id"]))
            if key in raw_parents:
                raise ValueError(f"duplicate raw article source: {uid}")
            raw_parents[key] = {"document_id": uid, "text": raw["body"], "source": raw}
            for index, native in enumerate(registry.get(uid, []), 1):
                published[platform, native] = f"{uid}:comment-{index:04d}"
            if uid in articles:
                expected = article_unit(_canonical(raw,line=i,parse_mode="json",source_sha=raw_hash,manifest_row=None))
                if expected != articles[uid]:
                    raise ValueError(f"article differs from raw source or source metadata: {uid}")
    if not set(articles).issubset({d["document_id"] for d in raw_parents.values()}):
        raise ValueError("article source is absent")
    comment_ids = {d["document_id"]:d for d in documents if d["record_type"] == "comment"}
    if len(articles) + len(comment_ids) != len(documents):
        raise ValueError("unknown source type or duplicate source ID")
    found = set()
    for platform in {d["source"]["platform"] for d in comment_ids.values()}:
        base = ROOT / "integrations"
        path = base / f"source/database/{platform}/{platform}_comments.csv"
        if platform not in PARENT_FIELDS:
            raise ValueError("unknown comment platform")
        originals, _ = comment_units(platform,path,PARENT_FIELDS[platform],raw_parents,base,published)
        for original in originals:
            uid = original["document_id"]
            if uid not in comment_ids:
                continue
            actual = comment_ids[uid]
            parent = articles.get(original["parent_document_id"])
            if parent is None:
                raise ValueError(f"missing parent source: {uid}")
            context = {"document_id":parent["document_id"], "title":parent["source"]["title"],
                       "text":parent["text"], "text_sha256":hashlib.sha256(parent["text"].encode()).hexdigest()}
            if actual != {**original, "parent_context":context}:
                raise ValueError(f"comment or parent differs from captured CSV: {uid}")
            found.add(uid)
    if found != set(comment_ids):
        raise ValueError("one or more comments do not match archived native IDs")
    return {"raw_article_file_sha256":raw_hash, "exact_article_text":True,
            "parent_contexts_checked":len(found), "exact_comment_source_occurrences":True}



def native_module_hashes(modules, name):
    if not modules:
        raise ValueError(f"{name}: empty native source list")
    repo = (ROOT / "integrations/upstream" / name).resolve()
    patches = (ROOT / "integrations/patches" / name).resolve()
    for relative, wanted in modules.items():
        source = (ROOT / relative).resolve()
        allowed = source.is_relative_to(repo) or (source.is_relative_to(patches) and source.suffix == ".patch")
        if not allowed or not source.is_file() or sha256(source) != wanted:
            raise ValueError(f"{name}: native source mismatch for {relative}")


def checked_exchange_pair(run_dir, rid):
    if not isinstance(rid,str) or len(rid)!=64 or any(c not in "0123456789abcdef" for c in rid):
        raise ValueError("invalid active Work request ID")
    exchange = Path(run_dir) / "exchange"
    envelope = json.loads((exchange / "requests" / f"{rid}.json").read_text())
    response = json.loads((exchange / "responses" / f"{rid}.json").read_text())
    _validate_response(envelope,response)
    if envelope["request_id"] != rid:
        raise ValueError("response file does not match its content address")
    return envelope["request"], response


def unit_request_context(doc, by_id):
    parent = by_id[doc["parent_document_id"]]["text"] if doc["record_type"] == "comment" else None
    return {"document_id":doc["document_id"], "record_type":doc["record_type"],
            "parent_document_id":doc.get("parent_document_id"),
            "text_sha256":hashlib.sha256(doc["text"].encode()).hexdigest(),
            "parent_text_sha256":hashlib.sha256(parent.encode()).hexdigest() if parent is not None else None}


def check_receipt(path, stage, name, run_dir, study, by_id, expected_ids, commit):
    receipt = json.loads(path.read_text(encoding="utf-8"))
    if receipt.get("run_id") != study["study_id"] or receipt.get("upstream_commit") != commit:
        raise ValueError(f"{stage}: stale receipt study or upstream")
    hashes = receipt.get("output_sha256", {})
    required_native_files = {
        "aicoe":{"native/project.qdpx","native/FINDINGS.md","native/synthesis/synthesis.json"},
        "content-analysis-plugin":{"blind-A/validator.txt","blind-B/validator.txt","codebook.csv","manifest.csv"},
        "socialscikit":{"project.json","icr.json","differences.json","excerpts.csv","votes.json"},
    }
    if name in required_native_files and not required_native_files[name].issubset(hashes):
        raise ValueError(f"{stage}: critical native output hashes missing")
    if "results.jsonl" not in hashes:
        raise ValueError(f"{stage}: missing output hash")
    for relative, wanted in hashes.items():
        artifact = (path.parent / relative).resolve()
        if not artifact.is_relative_to(path.parent.resolve()) or not artifact.is_file() or sha256(artifact) != wanted:
            raise ValueError(f"{stage}: output hash mismatch for {relative}")
    declared = receipt.get("input_units")
    if isinstance(declared, list):
        if len({u["document_id"] for u in declared}) != len(declared):
            raise ValueError(f"{stage}: duplicate receipt input")
        declared = {u["document_id"]: u for u in declared}
    if not isinstance(declared, dict) or set(declared) != set(expected_ids):
        raise ValueError(f"{stage}: wrong receipt input coverage")
    for uid, item in declared.items():
        expected = hashlib.sha256(by_id[uid]["text"].encode()).hexdigest()
        if item.get("text_sha256") != expected:
            raise ValueError(f"{stage}: stale receipt source {uid}")
        if by_id[uid]["record_type"] == "comment" and "parent_text_sha256" in item:
            expected_parent = hashlib.sha256(by_id[by_id[uid]["parent_document_id"]]["text"].encode()).hexdigest()
            if item["parent_text_sha256"] != expected_parent:
                raise ValueError(f"{stage}: stale receipt parent {uid}")
    modules = receipt.get("native_modules", {})
    if not modules or not receipt.get("native_entrypoint"):
        raise ValueError(f"{stage}: native code provenance missing")
    native_module_hashes(modules,name)
    if receipt.get("stage") != name or receipt.get("units") != len(expected_ids):
        raise ValueError(f"{stage}: wrong stage name or unit count")
    active = set(receipt.get("request_ids", []))
    by_unit = receipt.get("request_ids_by_unit", {})
    if by_unit:
        if set(by_unit) != set(expected_ids) or any(not ids for ids in by_unit.values()):
            raise ValueError(f"{stage}: incomplete per-unit Work receipt")
        active.update(rid for ids in by_unit.values() for rid in ids)
    if not active:
        raise ValueError(f"{stage}: no actual Work response bindings")
    for unit, ids in by_unit.items():
        for rid in ids:
            request, _ = checked_exchange_pair(run_dir,rid)
            expected = unit_request_context(by_id[unit],by_id)
            if revision := study.get("semantic_revisions",{}).get(unit):
                expected["semantic_revision"] = revision
            if request["context"] != expected:
                raise ValueError(f"{stage}: Work request attached to wrong source: {unit}")
    namespace = "content-analysis-plugin" if name == "socialscikit" else name
    expected_commit = commit if name != "socialscikit" else json.loads(
        (Path(run_dir) / "content-analysis/receipt.json").read_text())["upstream_commit"]
    tasks = []
    for rid in active:
        request, _ = checked_exchange_pair(run_dir,rid)
        if request["namespace"] != namespace or request["upstream_commit"] != expected_commit:
            raise ValueError(f"{stage}: wrong Work request namespace or version")
        tasks.append(request["task_type"])
        if namespace == "content-analysis-plugin":
            from integrations.qualitative.run import selected
            from integrations.qualitative.coding import HERE
            records = selected(list(by_id.values()),expected_ids)
            sources = [{"id":d["document_id"],"type":d["record_type"],"title":d["source"].get("title"),
                        "text":d["text"],"context_only_parent":d.get("parent_context")} for d in records]
            payload = json.loads(request["messages"][-1]["content"])
            if payload != {"sources":sources, "codebook":json.loads((HERE/"codebook.json").read_text())}:
                raise ValueError(f"{stage}: stale blind coding source, parent, or codebook")
        elif namespace == "aicoe":
            units = [{"id":uid,"kind":by_id[uid]["record_type"],"parent":by_id[uid].get("parent_document_id"),
                      "sha256":digest(by_id[uid]["text"])} for uid in sorted(expected_ids)]
            if request["context"].get("units") != units:
                raise ValueError("stale AICoE batch")
    if namespace == "content-analysis-plugin" and sorted(tasks) != ["blind-A","blind-B"]:
        raise ValueError(f"{stage}: exactly two distinct initial coder roles are required")
    if name == "socialscikit" and set(json.loads((Path(run_dir)/"content-analysis/receipt.json").read_text())["request_ids"]) != active:
        raise ValueError("SocialSciKit did not use this study's coding tables")
    if name == "aicoe" and set(tasks) != {"open-coding","consolidation","application","patterns","synthesis"}:
        raise ValueError("AICoE missing required stage responses")
    return active


def collect(run_dir, study, documents, selection, *, require_receipts=True, export_dir=None):
    """Validate evidence and merge the six actual native outputs without voting facts true."""
    from integrations.bridge.result_validate import validate_results

    run_dir = Path(run_dir)
    export_dir = Path(export_dir) if export_dir is not None else run_dir
    by_id = {d["document_id"]: d for d in documents}
    expected_commits = {r["name"]: r["commit"] for r in json.loads((ROOT / "integrations/manifest.json").read_text())["upstreams"]}
    combined, coverage, seen, active = [], {}, set(), set()
    for stage, name in STAGES.items():
        path = run_dir / stage / "results.jsonl"
        checked = validate_results(path, ROOT / study["units"])
        if checked["errors"]:
            raise ValueError(f"{stage}: {checked['errors']}")
        rows = read_jsonl(path)
        actual = {r["document_id"] for r in rows}
        if actual != set(selection[stage]):
            raise ValueError(f"{stage}: source coverage differs from declared selection")
        for row in rows:
            if row["tool"] != name or row["provenance"]["upstream_commit"] != expected_commits[name]:
                raise ValueError(f"{stage}: false upstream attribution")
            if row["run_id"] != study["study_id"] or row["status"] in ("error", "incomplete"):
                raise ValueError(f"{stage}: incomplete or mixed-run output")
            eid = row.get("evidence_id")
            if not eid or eid in seen:
                raise ValueError(f"{stage}: absent or repeated evidence identity")
            seen.add(eid)
            if "evidence_span" in row:
                begin, end = row.get("char_start"), row.get("char_end")
                if type(begin) is not int or type(end) is not int or not 0 <= begin < end <= len(by_id[row["document_id"]]["text"]):
                    raise ValueError(f"{eid}: invalid raw character interval")
                if by_id[row["document_id"]]["text"][begin:end] != row["evidence_span"]:
                    raise ValueError(f"{eid}: non-verbatim evidence")
                covered = [seg["segment_id"] for seg in by_id[row["document_id"]]["segments"]
                           if begin < seg["char_end"] and seg["char_start"] < end]
                if not covered or row.get("segment_id") != covered[0] or row.get("segment_ids") != covered:
                    raise ValueError(f"{eid}: evidence linked to wrong source segment")
            combined.append(row)
        receipt_path = run_dir / stage / "receipt.json"
        if require_receipts and not receipt_path.is_file():
            raise ValueError(f"{stage}: actual native execution receipt missing")
        if receipt_path.exists():
            active.update(check_receipt(receipt_path, stage, name, run_dir, study, by_id, selection[stage], expected_commits[name]))
            by_unit = json.loads(receipt_path.read_text()).get("request_ids_by_unit")
            if by_unit and any(r["provenance"].get("work_request_ids") != by_unit[r["document_id"]] for r in rows):
                raise ValueError(f"{stage}: evidence rows do not link to their own Work requests")
        coverage[name] = {
            "articles": sum(by_id[key]["record_type"] == "article" for key in actual),
            "comments": sum(by_id[key]["record_type"] == "comment" for key in actual),
            "result_rows": len(rows), "statuses": dict(Counter(row["status"] for row in rows)),
            "literal_evidence_rows": sum("evidence_span" in row for row in rows),
        }
    write_jsonl(export_dir / "evidence.jsonl", combined)
    exact_text_groups = {}
    for doc in documents:
        if doc["record_type"] == "article" and doc["text"].strip():
            key = hashlib.sha256(doc["text"].encode()).hexdigest()
            exact_text_groups.setdefault(key, []).append(doc["document_id"])
    duplicates = [ids for ids in exact_text_groups.values() if len(ids) > 1]
    write_json(export_dir / "coverage.json", {
        "study_id": study["study_id"], "sample_only": True, "sampling": study["sampling"],
        "unique_articles": sum(d["record_type"] == "article" for d in documents),
        "unique_comments": sum(d["record_type"] == "comment" for d in documents),
        "tools": coverage, "exact_duplicate_article_groups": duplicates,
        "result_rows_are_not_independent_people_or_events": True,
        "active_request_ids": sorted(active),
        "source_check": check_sources(documents),
    })
    return combined


def check_synthesis(run_dir, study, records):
    from integrations.native.synthesis import PARTS, response_schema
    import jsonschema
    root = Path(run_dir) / "synthesis"
    findings = read_jsonl(root / "findings.jsonl")
    native = read_jsonl(root / "native.jsonl")
    receipt = json.loads((root / "receipt.json").read_text())
    expected_commit = json.loads((Path(run_dir)/"docetl/receipt.json").read_text())["upstream_commit"]
    if receipt.get("upstream_commit") != expected_commit or receipt.get("stage") != "docetl-reduce":
        raise ValueError("unexpected synthesis upstream")
    native_module_hashes(receipt.get("native_modules"),"docetl")
    questions = {q["question_id"]: q["question"] for q in study["questions"]}
    if len(findings) != len(questions) or {f["question_id"] for f in findings} != set(questions):
        raise ValueError("missing or repeated synthesis questions")
    if len(native) != len(questions) or {f["question_id"] for f in native} != set(questions):
        raise ValueError("native reduce coverage differs")
    if digest(findings) != receipt.get("output_digest") or receipt.get("run_id") != study["study_id"]:
        raise ValueError("synthesis output hash or run mismatch")
    if receipt.get("input_rows") != len(records) or set(receipt.get("input_tools", [])) != set(STAGES.values()):
        raise ValueError("synthesis did not consume the declared six-tool evidence")
    by_native = {f["question_id"]: f for f in native}
    active = set()
    for finding in findings:
        qid = finding["question_id"]
        group = {r["evidence_id"]: r for r in records if r["question_id"] == qid}
        answer = {key: finding[key] for key in PARTS}
        jsonschema.validate(answer, response_schema(group))
        if finding["run_id"] != study["study_id"] or finding["question"] != questions[qid]:
            raise ValueError("synthesis question or study changed")
        if answer != {key: by_native[qid][key] for key in PARTS}:
            raise ValueError("findings differ from native reduce output")
        ids = finding.get("work_request_ids", [])
        if not ids or ids != receipt.get("request_ids_by_question", {}).get(qid):
            raise ValueError("synthesis response receipt missing")
        if receipt.get("input_evidence_by_question",{}).get(qid) != digest(group):
            raise ValueError("reduce receipt belongs to different evidence")
        for rid in ids:
            request, response = checked_exchange_pair(run_dir,rid)
            if (request["task_type"]!="reduce.cross-tool-synthesis" or request["namespace"]!="docetl"
                    or request["context"].get("question_id")!=qid or request["context"].get("evidence_sha256")!=digest(group)
                    or request["upstream_commit"]!=receipt["upstream_commit"] or json.loads(response["content"])!=answer):
                raise ValueError("synthesis no longer binds the current evidence or actual Work answer")
            active.add(rid)
    return active


def prepare_reduction(run_dir, study, documents, combined):
    """Join by original units and research questions after every unit was read."""
    parents = {d["document_id"]: d.get("parent_document_id") or d["document_id"] for d in documents}
    grouped, omissions = [], []
    for question in study["questions"]:
        selected = set(question["parents"])
        for row in combined:
            if parents[row["document_id"]] not in selected:
                continue
            if not row.get("evidence_span"):
                omissions.append({"question_id": question["question_id"], "evidence_id": row["evidence_id"],
                                  "reason": "No exact textual evidence; disposition retained in evidence.jsonl, not used to support a finding."})
                continue
            grouped.append({**row, "question_id": question["question_id"], "question": question["question"],
                            "parent_document_id": parents[row["document_id"]]})
    write_jsonl(Path(run_dir) / "synthesis-input.jsonl", grouped)
    write_json(Path(run_dir) / "synthesis-omissions.json", omissions)
    return grouped


def export_views(run_dir, documents):
    write_jsonl(Path(run_dir) / "readable-views.jsonl", [
        {"document_id": d["document_id"], "source_text_sha256": hashlib.sha256(d["text"].encode()).hexdigest(),
         "view": readable_view(d["text"])} for d in documents
    ])


def study_cases(study,documents):
    ids = study["case_units"]
    by_id = {doc["document_id"]:doc for doc in documents}
    if not ids or len(ids)!=len(set(ids)) or set(ids)-set(by_id):
        raise ValueError("empty, duplicated or unknown case sources")
    return [by_id[uid] for uid in ids]


def check_cases(run_dir,study,documents,evidence):
    from integrations.workbench.cases import verify
    root = Path(run_dir) / "cases"
    selected = study_cases(study,documents)
    receipt = verify(selected,evidence,Path(run_dir)/"exchange",root,study["study_id"])
    native_module_hashes(receipt.get("native_modules"),"docetl")
    expected_commit = json.loads((Path(run_dir)/"docetl/receipt.json").read_text())["upstream_commit"]
    if receipt.get("upstream_commit") != expected_commit or receipt.get("stage") != "docetl-case-events":
        raise ValueError("wrong native case stage")
    active = set()
    by_id = {d["document_id"]:d for d in documents}
    for uid,ids in receipt["request_ids_by_unit"].items():
        expected = unit_request_context(by_id[uid],by_id)
        for rid in ids:
            request, _ = checked_exchange_pair(run_dir,rid)
            context = request["context"]
            if (request["namespace"]!="docetl" or request["task_type"]!="map.case-events"
                    or request["upstream_commit"]!=expected_commit
                    or any(context.get(k)!=expected[k] for k in ("document_id","text_sha256","parent_text_sha256"))):
                raise ValueError(f"case request bound to wrong source: {uid}")
            active.add(rid)
    return active


def verify_run(run_dir,study,documents,selection):
    """Reconstruct projections off to the side. Verification never repairs an archive."""
    run_dir = Path(run_dir)
    inventory_report = inventory(run_dir/"exchange")
    if inventory_report["invalid"] or inventory_report["orphan_responses"]:
        raise ValueError("unanswered, invalid, or orphan Work objects in the archived exchange")
    with tempfile.TemporaryDirectory() as temp:
        rebuild = Path(temp)
        rows = collect(run_dir,study,documents,selection,export_dir=rebuild)
        records = prepare_reduction(rebuild,study,documents,rows)
        export_views(rebuild,documents)
        for name in ("coverage.json","evidence.jsonl","synthesis-input.jsonl","synthesis-omissions.json","readable-views.jsonl"):
            if sha256(rebuild/name) != sha256(run_dir/name):
                raise ValueError(f"archived projection differs from its sources: {name}")
        active = set(json.loads((rebuild/"coverage.json").read_text())["active_request_ids"])
        source_check = json.loads((rebuild/"coverage.json").read_text())["source_check"]
    manifest = json.loads((run_dir/"input-manifest.json").read_text())
    if manifest.get("study") != study or manifest.get("units_sha256")!=sha256(ROOT/study["units"]) or manifest.get("source_check")!=source_check:
        raise ValueError("input manifest no longer matches the study or source corpus")
    active.update(check_synthesis(run_dir,study,records))
    active.update(check_cases(run_dir,study,documents,rows))
    inventory_report = classify_exchange(run_dir,inventory_report,active)
    if inventory_report["pending"]:
        raise ValueError("unanswered Work requests")
    state = json.loads((run_dir/"run.json").read_text())
    states = state.get("stages",{})
    if (state.get("study_id")!=study["study_id"] or state.get("status")!="complete"
            or set(states)!=set(STAGES)|{"synthesis","cases"} or any(s.get("status")!="complete" for s in states.values())):
        raise ValueError("archived run did not finish every required stage")
    if set(state.get("active_request_ids", [])) != active or not active.issubset(set(inventory_report["answered_request_ids"])):
        raise ValueError("archive has unverified active Work responses")
    return {"status":"verified","source_units":len(documents),"evidence_rows":len(rows),
            "reduction_input_rows":len(records),"active_request_ids":sorted(active),
            "archived_extra_answers":len(set(inventory_report["answered_request_ids"])-active),
            "checks_are_not_human_semantic_accuracy":True}


def classify_exchange(run_dir, report, active):
    """Only retire a pending request in favor of its recorded, verified live successor."""
    path = Path(run_dir)/"exchange/superseded.json"
    if not path.is_file():
        return report
    if active is None:
        run_path = Path(run_dir)/"run.json"
        active = set(json.loads(run_path.read_text()).get("active_request_ids",[])) if run_path.is_file() else set()
    original_pending = {p["request_id"]:p for p in report["pending"]}
    replacements, retired = {}, {}
    known_ids = set(original_pending) | set(report["answered_request_ids"])
    for link in json.loads(path.read_text())["replacements"]:
        old, new = link["request_id"], link["replacement_id"]
        if (old in replacements or old not in original_pending or old == new or new not in known_ids
                or not isinstance(link["reason"],str) or not link["reason"].strip()):
            raise ValueError("invalid superseded Work request declaration")
        before = json.loads((path.parent/"requests"/f"{old}.json").read_text())["request"]
        after = json.loads((path.parent/"requests"/f"{new}.json").read_text())["request"]
        if (any(before[k]!=after[k] for k in ("namespace","task_type","upstream_commit")) or
                any(before["context"].get(k)!=after["context"].get(k) for k in ("document_id","question_id"))):
            raise ValueError("superseded Work request points to a different task or source")
        replacements[old] = link
    for old, link in replacements.items():
        current, seen = old, set()
        while current in replacements:
            if current in seen:
                raise ValueError("cycle in superseded Work requests")
            seen.add(current)
            current = replacements[current]["replacement_id"]
        if current in active and current in report["answered_request_ids"]:
            checked_exchange_pair(run_dir,current)
            retired[old] = {**link,"active_successor":current}
    return {**report,"pending":[v for k,v in original_pending.items() if k not in retired],
            "superseded_pending":list(retired.values())}



def run_all(study_path, run_dir, answers_from=None):
    study, documents, selection = load_study(study_path)
    run_dir = Path(run_dir)
    run_dir.mkdir(parents=True, exist_ok=True)
    if answers_from:
        import_answers(answers_from, run_dir / "exchange")
    os.environ.setdefault("LITELLM_LOCAL_MODEL_COST_MAP", "True")
    source_check = check_sources(documents)
    write_json(run_dir / "input-manifest.json", {"study": study, "units_sha256": sha256(ROOT / study["units"]),
                                                "source_check": source_check, "mode": "actual-native-execution-with-Work-responses"})
    export_views(run_dir, documents)
    from integrations.native.common import attach_context
    from integrations.native.runner import run as native_run
    from integrations.qualitative.run import run as qualitative_run, selected
    revisions = study.get("semantic_revisions", {})
    if set(revisions) - {d["document_id"] for d in documents}:
        raise ValueError("semantic revision references unknown source")
    enriched = attach_context([{**d, **({"semantic_revision":revisions[d["document_id"]]}
                                        if d["document_id"] in revisions else {})} for d in documents])
    states = {}
    for stage, name in STAGES.items():
        try:
            if stage in ("docetl", "langextract", "llmcode"):
                subset = [d for d in enriched if d["document_id"] in selection[stage]]
                states[stage] = {"status": "complete", "result": native_run(stage, subset, run_dir / "exchange", run_dir / stage, study["study_id"])}
            else:
                states[stage] = {"status": "complete", "result": qualitative_run(name, selected(documents, selection[stage]), run_dir / "exchange", run_dir / stage, study["study_id"])}
        except WorkPending as exc:
            states[stage] = {"status": "awaiting-work-gpt", "request_id": exc.request_id}
    if all(s["status"] == "complete" for s in states.values()):
        merged = collect(run_dir, study, documents, selection)
        records = prepare_reduction(run_dir, study, documents, merged)
        from integrations.native.synthesis import run as synthesize
        try:
            states["synthesis"] = {"status": "complete", "result": synthesize(records, run_dir / "exchange", run_dir / "synthesis", study["study_id"])}
            check_synthesis(run_dir, study, records)
        except WorkPending as exc:
            states["synthesis"] = {"status": "awaiting-work-gpt", "request_id": exc.request_id}
        from integrations.workbench.cases import run as run_cases
        try:
            cases = study_cases(study,documents)
            states["cases"] = {"status":"complete","result":run_cases(cases,merged,run_dir/"exchange",run_dir/"cases",study["study_id"])}
            check_cases(run_dir,study,documents,merged)
        except WorkPending as exc:
            states["cases"] = {"status":"awaiting-work-gpt","request_id":exc.request_id}
    exchange = inventory(run_dir / "exchange")
    status = "complete" if len(states) == 8 and all(s["status"] == "complete" for s in states.values()) else "awaiting-work-gpt"
    report = {"status": status, "study_id": study["study_id"], "stages": states,
              "exchange": exchange, "external_model_calls": 0,
              "replay_is_not_a_new_GPT_evaluation": True}
    if status == "complete":
        active = set(json.loads((run_dir/"coverage.json").read_text())["active_request_ids"])
        reduce_ids = states["synthesis"]["result"]["request_ids_by_question"]
        case_ids = states["cases"]["result"]["request_ids_by_unit"]
        active.update(rid for ids in [*reduce_ids.values(),*case_ids.values()] for rid in ids)
        report["active_request_ids"] = sorted(active)
    exchange = classify_exchange(run_dir,exchange,set(report.get("active_request_ids",[])))
    report["exchange"] = exchange
    if exchange["invalid"] or exchange["orphan_responses"]:
        report["status"] = "invalid-exchange"
    elif exchange["pending"]:
        report["status"] = "awaiting-work-gpt"
    write_json(run_dir / "run.json", report)
    return report


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("action", choices=["run", "verify", "collect", "status"])
    p.add_argument("--study", type=Path, default=DEFAULT_STUDY)
    p.add_argument("--run-dir", type=Path, required=True)
    p.add_argument("--answers-from", type=Path, help="an exchange directory containing actual previously authored Work responses")
    a = p.parse_args()
    if a.action == "run":
        report = run_all(a.study, a.run_dir, a.answers_from)
        print(json.dumps({"status": report["status"], "stages": {k: v["status"] for k, v in report["stages"].items()}}, ensure_ascii=False))
        return 0 if report["status"] == "complete" else (75 if report["status"] == "awaiting-work-gpt" else 1)
    if a.action == "status":
        state = classify_exchange(a.run_dir,inventory(a.run_dir / "exchange"),None)
        print(json.dumps(state, ensure_ascii=False, indent=2))
        return 1 if state["invalid"] or state["orphan_responses"] else (75 if state["pending"] else 0)
    study, documents, selection = load_study(a.study)
    if a.action == "verify":
        report = verify_run(a.run_dir,study,documents,selection)
        print(json.dumps(report,ensure_ascii=False))
        return 0
    rows = collect(a.run_dir, study, documents, selection)
    records = prepare_reduction(a.run_dir, study, documents, rows)
    export_views(a.run_dir, documents)
    state = inventory(a.run_dir / "exchange")
    if state["invalid"] or state["orphan_responses"]:
        raise ValueError("invalid exchange artifacts")
    print(json.dumps({"status": "verified", "source_units": len(documents), "evidence_rows": len(rows),
                      "reduction_input_rows": len(records), "checks_are_not_human_semantic_accuracy": True}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
