#!/usr/bin/env python3
"""Plan and run the six native workflows through one canonical handoff."""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

from .adapters import ROOT, all_adapters, DocETLAdapter, LangExtractAdapter, ContentAnalysisAdapter, AICoEAdapter, LLMCodeAdapter, SocialSciKitAdapter
from .result_validate import validate_results
from .validate import validate as validate_documents


CANONICAL = ROOT / "integrations" / "normalized" / "corpus.jsonl"


def _input_report() -> dict:
    """Validate the immutable handoff before any native process is started."""
    try:
        return validate_documents(CANONICAL)
    except (OSError, UnicodeError) as exc:
        return {"path": str(CANONICAL), "records": 0, "errors": [str(exc)], "status": "error"}


def _require_credentials(tool: str) -> None:
    """Fail before spawning a provider process when its key is absent."""
    required = {
        "docetl": ("OPENAI_API_KEY",),
        "langextract": ("OPENAI_API_KEY",),
        "aicoe": ("ANTHROPIC_API_KEY",),
        "LLMCode": ("OPENAI_API_KEY",),
    }.get(tool, ())
    missing = [name for name in required if not os.environ.get(name)]
    if missing:
        raise SystemExit(f"{tool} requires provider credential(s): {', '.join(missing)}")


def _result_report(path: Path, canonical: Path) -> dict:
    """Validate a result file and retain the report beside it for review."""
    if not path.is_file() or path.stat().st_size == 0:
        return {"path": str(path), "rows": 0, "run_ids": [],
                "errors": ["result file is missing or empty"], "status": "error"}
    try:
        return validate_results(path, canonical)
    except (OSError, UnicodeError, ValueError, json.JSONDecodeError) as exc:
        return {"path": str(path), "rows": 0, "run_ids": [],
                "errors": [f"result validation failed: {exc}"], "status": "error"}


def _write_result_report(path: Path, report: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.with_name(path.name + ".validation.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _docetl_pipeline(run_dir: Path) -> Path:
    """Materialize a run-scoped pipeline while keeping the checked-in template pinned."""
    template = ROOT / "integrations" / "pipelines" / "docetl.yaml"
    pipeline = run_dir / "docetl" / "pipeline.yaml"
    pipeline.parent.mkdir(parents=True, exist_ok=True)
    text = template.read_text(encoding="utf-8")
    text = text.replace("integrations/runs/college-analyses", run_dir.resolve().as_posix())
    pipeline.write_text(text, encoding="utf-8")
    return pipeline


def doctor() -> dict:
    checks = [adapter.check() for adapter in all_adapters()]
    input_report = _input_report()
    dirty = []
    for item in checks:
        status = subprocess.run(["git", "-C", item["path"], "status", "--porcelain"], capture_output=True, text=True)
        if status.stdout.strip():
            dirty.append(item["tool"])
    return {"schema_version": "college-analyses.doctor/v1", "checks": checks,
            "canonical_input": input_report,
            "dirty_upstreams": dirty,
            "status": "ok" if (input_report["status"] == "ok"
                                 and all(x["status"] == "ok" for x in checks)
                                 and not dirty) else "review"}


def plan(run_dir: Path) -> dict:
    canonical = CANONICAL
    return {
        "schema_version": "college-analyses.plan/v1",
        "status": "planned",
        "execution": "not-run",
        "offline_smoke": "not-run",
        "run_dir": str(run_dir),
        "input": str(canonical),
        "handoffs": [
            {"stage": 1, "tool": "docetl", "native_entrypoint": "docetl run integrations/pipelines/docetl.yaml", "input": str(canonical), "output": str(run_dir / "docetl"), "status": "planned"},
            {"stage": 2, "tool": "langextract", "native_entrypoint": "langextract.extract", "input": str(canonical), "output": str(run_dir / "langextract/results.jsonl"), "status": "planned"},
            {"stage": 3, "tool": "content-analysis-plugin", "native_entrypoint": "skills/content-analysis + scripts/validate_coding.py", "input": str(run_dir / "content-analysis"), "output": str(run_dir / "content-analysis/validated"), "status": "planned"},
            {"stage": 4, "tool": "aicoe", "native_entrypoint": "python cli.py --input <transcript-dir> --stages 1 2 3 4 5", "input": str(run_dir / "aicoe/input"), "output": str(run_dir / "aicoe/runs"), "status": "planned"},
            {"stage": 5, "tool": "LLMCode", "native_entrypoint": "llmcode.coding.code_texts", "input": str(run_dir / "llmcode/input.csv"), "output": str(run_dir / "llmcode/coded.csv"), "status": "planned"},
            {"stage": 6, "tool": "socialscikit", "native_entrypoint": "socialscikit quantikit/qualikit", "input": str(run_dir / "socialscikit"), "output": str(run_dir / "socialscikit/project.json"), "status": "planned"},
        ],
        "notes": ["All stages receive stable document/segment IDs.", "This is a plan only. It creates no result files and makes no claims about execution.", "Offline smoke tests are not run by --plan; use the bridge test suite before any provider call.", "Plugin and AGPL license gates must be reviewed before any external deployment."],
    }


def execute(tool: str, run_dir: Path, model: str) -> int:
    run_dir.mkdir(parents=True, exist_ok=True)
    canonical = CANONICAL
    input_report = _input_report()
    if input_report["status"] != "ok":
        raise SystemExit("canonical input failed validation; no native process was started")
    _require_credentials(tool)
    if tool == "langextract":
        output = run_dir / "langextract/results.jsonl"
        if output.exists():
            raise SystemExit(f"result already exists; choose a new --run-dir: {output}")
        command = LangExtractAdapter().command(canonical, output, model)
        code = subprocess.call(command, cwd=ROOT)
        report = _result_report(output, canonical)
        _write_result_report(output, report)
        if code != 0 or report["status"] != "ok":
            return code or 1
        return 0
    if tool == "docetl":
        adapter = DocETLAdapter()
        output = run_dir / "docetl" / "results.jsonl"
        if output.exists():
            raise SystemExit(f"result already exists; choose a new --run-dir: {output}")
        # The checked-in pipeline is rooted at the repository. Materialize a
        # run-scoped copy so custom --run-dir values cannot write elsewhere.
        code = subprocess.call(adapter.command(_docetl_pipeline(run_dir)), cwd=ROOT, env=adapter.env())
        report = _result_report(output, canonical)
        _write_result_report(output, report)
        if code != 0 or report["status"] != "ok":
            return code or 1
        return 0
    if tool == "aicoe":
        adapter = AICoEAdapter()
        input_dir = run_dir / "aicoe" / "input"
        if not input_dir.is_dir():
            raise SystemExit(f"AICoE input directory is missing: {input_dir}")
        code = subprocess.call(adapter.command(input_dir, model), cwd=adapter.path, env=adapter.env())
        produced = any(path.is_file() for path in input_dir.rglob("*"))
        if code == 0 and not produced:
            raise SystemExit("AICoE exited without writing a run artifact")
        return code or (0 if produced else 1)
    if tool == "LLMCode":
        raise SystemExit("prepare integrations/runs/<id>/llmcode/input.csv and a coding instruction before executing LLMCode")
    if tool == "content-analysis-plugin":
        raise SystemExit("Content Analysis is an assistant skill; provide its native coded_data/codebook/manifest/summary files before validation")
    if tool == "socialscikit":
        raise SystemExit("SocialSciKit is interactive; provide an explicit project adapter before launching its UI")
    raise SystemExit(f"unknown tool: {tool}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--doctor", action="store_true")
    parser.add_argument("--plan", action="store_true")
    parser.add_argument("--execute", choices=[a.name for a in all_adapters()])
    parser.add_argument("--run-dir", type=Path, default=ROOT / "integrations" / "runs" / "college-analyses")
    parser.add_argument("--model", default="gpt-4o-mini")
    parser.add_argument("--allow-llm", action="store_true", help="required acknowledgement before native model calls")
    args = parser.parse_args()
    if args.doctor:
        report = doctor(); print(json.dumps(report, ensure_ascii=False, indent=2)); return 0 if report["status"] == "ok" else 1
    if args.plan or not args.execute:
        report = plan(args.run_dir); print(json.dumps(report, ensure_ascii=False, indent=2)); return 0
    if not args.allow_llm:
        raise SystemExit("native execution can call an external model; repeat with --allow-llm after checking provider/cost settings")
    return execute(args.execute, args.run_dir, args.model)


if __name__ == "__main__":
    raise SystemExit(main())
