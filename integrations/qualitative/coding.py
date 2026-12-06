"""Apply the content-analysis skill and compare two independent Work coders."""
from __future__ import annotations

from collections import defaultdict
import json
from pathlib import Path
import subprocess
import sys

from integrations.qualitative.common import receipt, result, upstream, write_csv, write_json, write_rows
from integrations.workbench.exchange import WorkExchange, WorkPending, digest

HERE = Path(__file__).resolve().parent
FLAGS = ["", "context_missing", "possible_irony", "competing_codes", "insufficient_basis", "other"]
ROLES = ("blind-A", "blind-B")


def code_pair(documents, exchange_dir):
    folder, commit = upstream("content-analysis-plugin")
    skill_path = folder / "skills/content-analysis/SKILL.md"
    book = json.loads((HERE / "codebook.json").read_text())
    code_ids = [c["id"] for c in book["codebook"]]
    item = {"type":"object", "required":["code","quote","note","review"], "additionalProperties":False,
            "properties":{"code":{"enum":[*code_ids,"UNCODED"]}, "quote":{"type":"string","minLength":1},
                          "review":{"enum":FLAGS},"note":{"type":"string"}}}
    ids = [d["document_id"] for d in documents]
    if not ids or len(set(ids)) != len(ids):
        raise ValueError("expected nonempty distinct source units")
    schema = {"type":"object","additionalProperties":False,"required":ids,
              "properties":{key:{"type":"array","minItems":1,"items":item} for key in ids}}
    prompt = [{"role":"system","content":"按固定编码表独立判读；未用人类金标准校准，仅按定义与纳排条件。每单元逐码判断，每码仅一次引原文。正文与评论分别处理，正文仅用于解释评论语境。"},
              {"role":"user","content":json.dumps({"codebook":book,"sources":[
                  {"id":d["document_id"],"type":d["record_type"],"title":d["source"].get("title"),"text":d["text"],
                   "context_only_parent":d.get("parent_context")} for d in documents]},ensure_ascii=False)}]
    exchange = WorkExchange(exchange_dir, "content-analysis-plugin", commit,
                            context={"skill_sha256":digest(skill_path.read_text()),"codebook_version":book["version"]})
    answers, pending = {}, []
    for role in ROLES:
        try:
            answers[role] = json.loads(exchange.complete(prompt, task_type=role, response_format=schema,
                                        metadata={"method":"independent coding before consensus"}))
        except WorkPending as e:
            pending.append(e)
    if pending:
        raise pending[0]
    return folder, commit, book, answers, exchange.completed_request_ids


def assignment_rows(documents, answers, role, book):
    rows = []
    for i, doc in enumerate(documents):
        key = doc["document_id"]
        items = answers[role][key]
        codes = [a["code"] for a in items]
        if len(codes) != len(set(codes)) or ("UNCODED" in codes and len(codes) != 1):
            raise ValueError(f"{role}/{key}: duplicate code or contradictory UNCODED")
        for a in items:
            if not a["quote"].strip() or doc["text"].count(a["quote"]) != 1:
                raise ValueError(f"{role}/{key}/{a['code']}: quote missing or ambiguous in source")
            rows.append({
                "Document ID":key, "Unit ID":key, "Assignment ID":f"{role}-{i+1}-{a['code']}",
                "Text excerpt":a["quote"],"Code ID":a["code"],"Prompting":"n/a",
                "Codebook version":book["version"],"Language":"original",
                "Source type":doc["record_type"],"Review":a["review"],"Coder notes":a["note"]})
    return rows


def validate_plugin(folder, root, documents, book, answers):
    root.mkdir(parents=True, exist_ok=True)
    sources = root / "sources"
    sources.mkdir(exist_ok=True)
    manifest = []
    for i, doc in enumerate(documents):
        file = f"unit-{i+1:03}.txt"
        (sources / file).write_text(doc["text"], encoding="utf-8")
        manifest.append({"Document ID":doc["document_id"],"Source file":file,"Status":"coded","Units":1,
                         "Source type":doc["record_type"],"Parent document":doc.get("parent_document_id") or doc["document_id"]})
    write_csv(root / "manifest.csv", manifest, list(manifest[0]))
    examples = json.loads((HERE / "development_examples.json").read_text())
    entries = [{"Code ID":c["id"],"Code name":c["name"],"Definition":c["definition"],
                "Inclusion criteria":c["include"],"Exclusion criteria":c["exclude"],
                "Example excerpt":examples[c["id"]][1],"Development source":examples[c["id"]][0],
                "Co-coding rule":"multiple independent themes per unit","Gate":"apply when definition holds",
                "Required textual basis":"","Nearest alternative codes":"","Decisive difference":"",
                "Boundary example":"","Status":"active","Version":book["version"]} for c in book["codebook"]]
    write_csv(root / "codebook.csv", entries, list(entries[0]))
    parent = {r["Document ID"]:r["Parent document"] for r in manifest}
    for role in ROLES:
        out = root / role
        out.mkdir(exist_ok=True)
        rows = assignment_rows(documents, answers, role, book)
        write_csv(out / "coded.csv", rows, list(rows[0]))
        groups = defaultdict(list)
        for row in rows:
            if row["Code ID"] != "UNCODED":
                groups[(row["Code ID"],row["Source type"])].append(row)
        summary = [{"Code ID":code,"Source type":kind,"Assignments":len(group),
                    "Units":len({r["Unit ID"] for r in group}),
                    "Documents":len({parent[r["Document ID"]] for r in group})}
                   for (code,kind),group in sorted(groups.items())]
        write_csv(out / "frequencies.csv", summary, ["Code ID","Source type","Assignments","Units","Documents"])
        args = [sys.executable,str(folder / "scripts/validate_coding.py"),
                "--coded",str(out / "coded.csv"),"--codebook",str(root / "codebook.csv"),
                "--manifest",str(root / "manifest.csv"),"--sources",str(sources),
                "--summary",str(out / "frequencies.csv"),"--codebook-version",book["version"]]
        proc = subprocess.run(args,capture_output=True,text=True)
        (out / "validator.txt").write_text(proc.stdout+proc.stderr,encoding="utf-8")
        if proc.returncode or "RESULT: PASS" not in proc.stdout:
            raise ValueError(f"{role} original plugin validator did not pass: {proc.stdout[-500:]}")


def run(tool, documents, exchange_dir, output_dir, run_id):
    folder, commit, book, answers, request_ids = code_pair(documents, exchange_dir)
    root = Path(output_dir)
    root.mkdir(parents=True, exist_ok=True)
    if tool == "socialscikit":
        from integrations.qualitative.social import export
        return export(documents, book, answers, root, run_id, commit, exchange_dir, request_ids)
    validate_plugin(folder,root,documents,book,answers)
    rows = []
    for role in ROLES:
        for doc in documents:
            for a in answers[role][doc["document_id"]]:
                row = result(doc,tool,commit,run_id,a["code"],a["quote"],
                             {"coder":role,"review":a["review"],"note":a["note"],"version":book["version"]})
                if a["review"] or a["code"] == "UNCODED":
                    row["status"] = "review"
                rows.append(row)
    write_rows(root / "results.jsonl",rows)
    receipt(root,tool,commit,run_id,documents,exchange_dir,request_ids,
            ["skills/content-analysis/SKILL.md","scripts/validate_coding.py"],
            "content-analysis SKILL Steps 1–8; scripts/validate_coding.py:main for each independent coder",
            "Two actual Work coders apply the uncalibrated codebook to the same units. The upstream validator reads both exports, original texts and stratified frequencies.")
    return {"tool":tool,"upstream_commit":commit,"rows":len(rows),"validator":"PASS","coders":list(ROLES)}
