from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path
import subprocess
import sys

from integrations.workbench.exchange import digest

ROOT = Path(__file__).resolve().parents[2]


def upstream(tool):
    manifest = json.loads((ROOT / "integrations/manifest.json").read_text())
    entry = next(item for item in manifest["upstreams"] if item["name"] == tool)
    folder = ROOT / entry["path"]
    actual = subprocess.check_output(["git", "-C", str(folder), "rev-parse", "HEAD"], text=True).strip()
    if actual != entry["commit"]:
        raise ValueError(f"{tool}: expected {entry['commit']}, found {actual}")
    if str(folder) not in sys.path:
        sys.path.insert(0, str(folder))
    return folder, actual


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def write_rows(path, rows):
    path.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows), encoding="utf-8")


def write_csv(path, rows, fields):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def result(doc, tool, commit, run_id, label, quote, value):
    from integrations.native.common import evidence
    row = evidence(doc, tool, commit, run_id, 0, label, value, quote=quote)
    row["evidence_id"] = digest([tool, run_id, doc["document_id"], label, quote, value])
    return row


def receipt(root, tool, commit, run_id, documents, exchange_dir, request_ids, modules, entry, boundary):
    root = Path(root)
    namespace = "content-analysis-plugin" if tool == "socialscikit" else tool
    requests = []
    for identifier in sorted(set(request_ids)):
        envelope = json.loads((Path(exchange_dir) / "requests" / f"{identifier}.json").read_text())
        request = envelope["request"]
        if request["namespace"] != namespace:
            raise ValueError(f"unexpected {namespace} request {identifier}")
        requests.append({"task_type":request["task_type"],"id":identifier})
    if not requests:
        raise ValueError("missing verified Work answers")
    paths = [Path("integrations/upstream") / tool / name for name in modules]
    loaded = {}
    if tool != "content-analysis-plugin":  # Its validator is invoked by exact script path in a subprocess.
        for relative, path in zip(modules, paths):
            module_name = relative.removesuffix(".py").replace("/", ".")
            module = sys.modules.get(module_name)
            actual = Path(getattr(module, "__file__", "")).resolve()
            if actual != (ROOT / path).resolve():
                raise ValueError(f"{module_name} was not loaded from pinned source {path}")
            loaded[module_name] = str(actual.relative_to(ROOT))
    data = {
        "schema_version":"college-analyses.native-receipt/v1", "run_id":run_id, "stage":tool,
        "tool":tool,"upstream_commit":commit,"mode":"current-work-response-replay",
        "native_entrypoint":entry,"native_modules":{str(path):hashlib.sha256((ROOT/path).read_bytes()).hexdigest() for path in paths},
        "units":len(documents),"input_units":[{"document_id":d["document_id"],"record_type":d["record_type"],
                                            "text_sha256":hashlib.sha256(d["text"].encode()).hexdigest()} for d in documents],
        "loaded_native_modules":loaded,
        "request_ids":[r["id"] for r in requests],"active_requests":requests,"request_namespace":namespace,
        "transport_boundary":boundary,"external_model_calls":0,
        "output_sha256":{str(path.relative_to(root)):hashlib.sha256(path.read_bytes()).hexdigest()
                         for path in sorted(root.rglob("*")) if path.is_file() and path.name != "receipt.json"},
    }
    write_json(root/"receipt.json", data)
    return data
