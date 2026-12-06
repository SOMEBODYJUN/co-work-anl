"""Run a qualitative tool on a named set of whole canonical source units."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from integrations.workbench.exchange import WorkPending

HERE = Path(__file__).resolve().parent
TOOLS = ("content-analysis-plugin", "aicoe", "socialscikit")


def run(tool, documents, exchange_dir, output_dir, run_id):
    if tool == "aicoe":
        from integrations.qualitative.aicoe_work import run as execute
    elif tool in ("socialscikit", "content-analysis-plugin"):
        from integrations.qualitative.coding import run as coding
        return coding(tool, documents, exchange_dir, output_dir, run_id)
    else:
        raise ValueError(f"unknown tool {tool}")
    return execute(documents, exchange_dir, output_dir, run_id)


def selected(documents, ids):
    by_id = {doc["document_id"]: doc for doc in documents}
    if len(by_id) != len(documents) or len(set(ids)) != len(ids):
        raise ValueError("duplicate input or selection IDs")
    enriched = []
    for key in ids:
        doc = dict(by_id[key])
        parent_id = doc.get("parent_document_id")
        if parent_id:
            doc["parent_context"] = {"id": parent_id, "text": by_id[parent_id]["text"]}
        enriched.append(doc)
    return enriched


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--tool", choices=TOOLS, required=True)
    p.add_argument("--units", type=Path, required=True)
    p.add_argument("--selection", type=Path, default=HERE / "pilot_selection.json")
    p.add_argument("--run-dir", type=Path, required=True)
    p.add_argument("--run-id", required=True)
    a = p.parse_args()
    numbered = json.loads(a.selection.read_text())[a.tool]
    with a.units.open(encoding="utf-8") as stream:
        documents = [json.loads(line) for line in stream if line.strip()]
    dest = "content-analysis" if a.tool == "content-analysis-plugin" else a.tool
    try:
        output = run(a.tool, selected(documents, numbered), a.run_dir / "exchange", a.run_dir / dest, a.run_id)
    except WorkPending as pending:
        print(json.dumps({"status":"pending","request_id":pending.request_id}))
        return 2
    print(json.dumps(output, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
