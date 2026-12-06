"""Use a real DocETL map to turn grounded evidence into people and event tables.

No automatic cross-document identity merge is performed. A source can describe
several people; each person can have multiple applications and changing states.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
import csv
import hashlib
import json
from pathlib import Path

from integrations.native.common import attach_context, context_text, pinned_commit, module_fingerprints
from integrations.native.docetl_runtime import execute
from integrations.workbench.exchange import WorkExchange, WorkPending, digest, _validate_response
from integrations.workbench.io import read_jsonl, write_json, write_jsonl, sha256

PARTS = ("persons", "attributes", "events", "limits")
PHASES = ["internal_eligibility", "camp_entry", "camp_assessment", "mentor_contact", "mentor_offer",
          "department_assessment", "pre_admission", "waitlist", "withdrawal", "final_choice", "unspecified"]
RESULTS = ["not_entered", "entered", "certificate_awarded", "oral_offer", "preliminary_offer", "offer_reported",
           "waiting_list", "waitlist_converted", "withdrew", "final_choice", "internal_qualification_lost", "internal_qualification_not_obtained",
           "no_assessment", "no_offer", "reply_received", "unknown"]
FIELDS = ["university", "major", "rank", "rank_percent", "cet4", "cet6", "competition", "research_experience",
          "publication", "preferences", "other"]
PROMPT = """{{ input.document_id }}
把本单元原文及已有精确证据转换为研究案例表。只建立原文明确出现的人；单元内用P1、P2等，不猜真实姓名，不假设不同文章是同一人。发帖者和评论者分开。事实均是来源中的自述或转述，不因有坐标视为外部核实。
输出persons(local_id,role,description)、attributes(person_local_id,field,value,evidence_ids)、events(person_local_id,school,program,degree,phase,result_type,outcome_text,time_text,evidence_ids,note)、limits。
role用self_report或reported_other。背景field取university,major,rank,rank_percent,cet4,cet6,competition,research_experience,publication,preferences,other。
phase取internal_eligibility,camp_entry,camp_assessment,mentor_contact,mentor_offer,department_assessment,pre_admission,waitlist,withdrawal,final_choice,unspecified。
result_type取not_entered,entered,certificate_awarded,oral_offer,preliminary_offer,offer_reported,waiting_list,waitlist_converted,withdrew,final_choice,internal_qualification_lost,internal_qualification_not_obtained,no_assessment,no_offer,reply_received,unknown。
未知字符串留空并在note说明；time_text只写原文时间，不以当前年份补足。不可把问题当事实，把高位候补的自信预测当已转正，把导师口头承诺当正式录取，把退出当拒录，或把无论文当无科研。未获得校内资格与曾获得后被撤销是不同结果。仅说“滑铁卢”等自评失利但没明确录取结果时，result_type用unknown；只说面试而未说明考核组织层级时phase用unspecified。准确保留补录批次，不将第二批补录改成举办第二轮夏令营。每项attributes/events至少引用一个本单元证据ID。无明确人物时persons/attributes/events为空并说明局限。不要从学校名称猜学位。
{{ input.context_description }}
唯一目标原文：
{{ input.text }}
已有精确证据（来自同一原文的多工具结果不是独立来源）：
{{ input.evidence_json }}"""
NATIVE_SCHEMA = {
    "persons": "list[{local_id: string, role: string, description: string}]",
    "attributes": "list[{person_local_id: string, field: string, value: string, evidence_ids: list[string]}]",
    "events": "list[{person_local_id: string, school: string, program: string, degree: string, phase: string, result_type: string, outcome_text: string, time_text: string, evidence_ids: list[string], note: string}]",
    "limits": "list[string]",
}


def schema(evidence_ids):
    string = {"type": "string"}
    nonempty = {"type": "string", "minLength": 1}
    ref = {"type": "array", "minItems": 1, "uniqueItems": True,
           "items": {"enum": sorted(evidence_ids)}}
    def array(properties):
        return {"type": "array", "items": {"type": "object", "additionalProperties": False,
                                             "required": list(properties), "properties": properties}}
    return {"type": "object", "required": list(PARTS), "additionalProperties": False, "properties": {
        "persons": array({"local_id": {"type": "string", "pattern": "^P[1-9][0-9]*$"},
                          "role": {"enum": ["self_report", "reported_other"]}, "description": nonempty}),
        "attributes": array({"person_local_id": nonempty, "field": {"enum": FIELDS}, "value": nonempty, "evidence_ids": ref}),
        "events": array({"person_local_id": nonempty, "school": string, "program": string, "degree": string,
                         "phase": {"enum": PHASES}, "result_type": {"enum": RESULTS}, "outcome_text": nonempty,
                         "time_text": string, "evidence_ids": ref, "note": string}),
        "limits": {"type": "array", "minItems": 1, "items": nonempty},
    }}


def validate_answer(answer, evidence_ids):
    import jsonschema
    jsonschema.validate(answer, schema(evidence_ids))
    people = [p["local_id"] for p in answer["persons"]]
    if len(people) != len(set(people)):
        raise ValueError("duplicate person identity within source")
    for kind in ("attributes", "events"):
        for item in answer[kind]:
            if item["person_local_id"] not in people:
                raise ValueError("unbound case person")


def project_tables(native):
    people, attributes, events = [], [], []
    for row in native:
        uid = row["document_id"]
        for person in row["persons"]:
            people.append({"person_id": f"{uid}:{person['local_id']}", "document_id": uid,
                           "role": person["role"], "description": person["description"], "limits": row["limits"]})
        for kind, table in (("attributes", attributes), ("events", events)):
            for i, item in enumerate(row[kind], 1):
                table.append({"record_id": f"{uid}:{kind}:{i:03}", "document_id": uid,
                              "person_id": f"{uid}:{item['person_local_id']}",
                              **{k: v for k, v in item.items() if k != "person_local_id"}})
    return {"people": people, "attributes": attributes, "events": events}


def csv_projection(table):
    return [{k: json.dumps(v, ensure_ascii=False) if isinstance(v, list) else str(v) for k, v in item.items()} for item in table]


def run(documents, evidence, exchange_dir, output_dir, run_id):
    documents = attach_context(documents)
    commit = pinned_commit("docetl")
    ids = {d["document_id"] for d in documents}
    by_unit = defaultdict(list)
    for item in evidence:
        if item["document_id"] in ids and item.get("evidence_span"):
            by_unit[item["document_id"]].append(item)
    inputs, exchanges = [], {}
    for doc in documents:
        uid = doc["document_id"]
        rows = sorted(by_unit[uid], key=lambda r: r["evidence_id"])
        if not rows:
            raise ValueError("case extraction requires previously grounded source evidence")
        exchanges[uid] = WorkExchange(exchange_dir, "docetl", commit, {
            "document_id": uid, "text_sha256": hashlib.sha256(doc["text"].encode()).hexdigest(),
            "parent_text_sha256": hashlib.sha256(doc["parent_text"].encode()).hexdigest() if doc["record_type"] == "comment" else None,
            "evidence_sha256": digest(rows),
        })
        inputs.append({"document_id": uid, "text": doc["text"], "context_description": context_text(doc),
                       "evidence_json": json.dumps(rows, ensure_ascii=False, sort_keys=True, separators=(",", ":"))})

    def complete(messages, native_schema):
        uid = messages[0]["content"].split("\n", 1)[0]
        permitted = {r["evidence_id"] for r in by_unit[uid]}
        response = exchanges[uid].complete(messages, task_type="map.case-events", response_format=schema(permitted),
                                            metadata={"native_schema": native_schema})
        answer = json.loads(response)
        validate_answer(answer, permitted)
        return answer

    output = execute(inputs, {"name": "case_events", "type": "map", "prompt": PROMPT,
                              "output": {"schema": NATIVE_SCHEMA}}, complete)
    output.sort(key=lambda r: r["document_id"])
    if {r["document_id"] for r in output} != ids or len(output) != len(ids):
        raise ValueError("native case map changed source coverage")
    root = Path(output_dir)
    root.mkdir(parents=True, exist_ok=True)
    native = [{"document_id": r["document_id"], **{key: r[key] for key in PARTS}} for r in output]
    write_jsonl(root / "native.jsonl", native)
    tables = project_tables(native)
    for name, table in tables.items():
        write_jsonl(root / f"{name}.jsonl", table)
        if table:
            with (root / f"{name}.csv").open("w", encoding="utf-8-sig", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=list(table[0]))
                writer.writeheader()
                writer.writerows(csv_projection(table))
    receipt = {"run_id": run_id, "upstream_commit": commit, "stage": "docetl-case-events",
               "native_entrypoint": "docetl.runner.DSLRunner / MapOperation",
               "native_modules": module_fingerprints("docetl", ["docetl.runner", "docetl.operations.map"]),
               "input_units": sorted(ids), "people": len(tables["people"]), "events": len(tables["events"]),
               "request_ids_by_unit": {uid: e.completed_request_ids for uid, e in exchanges.items()},
               "evidence_digest_by_unit": {uid: digest(sorted(by_unit[uid], key=lambda r: r["evidence_id"])) for uid in ids},
               "output_sha256": {p.name: sha256(p) for p in sorted(root.iterdir()) if p.is_file() and p.name != "receipt.json"}}
    write_json(root / "receipt.json", receipt)
    return receipt


def verify(documents, evidence, exchange_dir, output_dir, run_id):
    root = Path(output_dir)
    receipt = json.loads((root / "receipt.json").read_text())
    native = read_jsonl(root / "native.jsonl")
    expected = {d["document_id"] for d in documents}
    if receipt["run_id"] != run_id or set(receipt["input_units"]) != expected or {r["document_id"] for r in native} != expected:
        raise ValueError("case study source coverage differs")
    for file, wanted in receipt["output_sha256"].items():
        artifact = (root / file).resolve()
        if not artifact.is_relative_to(root.resolve()) or sha256(artifact) != wanted:
            raise ValueError(f"case artifact changed: {file}")
    for name, table in project_tables(native).items():
        if read_jsonl(root / f"{name}.jsonl") != table:
            raise ValueError(f"derived case table differs from real native output: {name}")
        if table:
            with (root / f"{name}.csv").open(encoding="utf-8-sig", newline="") as stream:
                actual = list(csv.DictReader(stream))
            if actual != csv_projection(table):
                raise ValueError(f"derived case CSV differs from real native output: {name}")
    for row in native:
        uid = row["document_id"]
        group = sorted([r for r in evidence if r["document_id"] == uid and r.get("evidence_span")], key=lambda r: r["evidence_id"])
        answer = {k: row[k] for k in PARTS}
        validate_answer(answer, {r["evidence_id"] for r in group})
        ids = receipt["request_ids_by_unit"][uid]
        if not ids or receipt["evidence_digest_by_unit"][uid] != digest(group):
            raise ValueError("case evidence receipt changed")
        for rid in ids:
            request = json.loads((Path(exchange_dir) / "requests" / f"{rid}.json").read_text())
            response = json.loads((Path(exchange_dir) / "responses" / f"{rid}.json").read_text())
            _validate_response(request, response)
            if json.loads(response["content"]) != answer or request["request"]["context"]["evidence_sha256"] != digest(group):
                raise ValueError("case output differs from actual native Work answer")
    return receipt


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--study", type=Path, default=Path("integrations/workbench/study.json"))
    p.add_argument("--run-dir", type=Path, required=True)
    a = p.parse_args()
    study = json.loads(a.study.read_text())
    documents = [d for d in read_jsonl(study["units"]) if d["document_id"] in study["case_units"]]
    try:
        print(json.dumps(run(documents, read_jsonl(a.run_dir / "evidence.jsonl"), a.run_dir / "exchange", a.run_dir / "cases", study["study_id"]), ensure_ascii=False))
    except WorkPending as e:
        print(json.dumps({"status": "awaiting-work-gpt", "request_id": e.request_id}))
        return 75
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
