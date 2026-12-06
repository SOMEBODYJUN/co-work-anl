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


def doctor() -> dict:
    checks = [adapter.check() for adapter in all_adapters()]
    dirty = []
    for item in checks:
        status = subprocess.run(["git", "-C", item["path"], "status", "--porcelain"], capture_output=True, text=True)
        if status.stdout.strip():
            dirty.append(item["tool"])
    return {"schema_version": "college-analyses.doctor/v1", "checks": checks,
            "dirty_upstreams": dirty,
            "status": "ok" if all(x["status"] == "ok" for x in checks) and not dirty else "review"}


def plan(run_dir: Path) -> dict:
    canonical = ROOT / "integrations" / "normalized" / "corpus.jsonl"
    return {
        "schema_version": "college-analyses.plan/v1",
        "run_dir": str(run_dir),
        "input": str(canonical),
        "handoffs": [
            {"stage": 1, "tool": "docetl", "native_entrypoint": "docetl run integrations/pipelines/docetl.yaml", "input": str(canonical), "output": str(run_dir / "docetl")},
            {"stage": 2, "tool": "langextract", "native_entrypoint": "langextract.extract", "input": str(canonical), "output": str(run_dir / "langextract/results.jsonl")},
            {"stage": 3, "tool": "content-analysis-plugin", "native_entrypoint": "skills/content-analysis + scripts/validate_coding.py", "input": str(run_dir / "content-analysis"), "output": str(run_dir / "content-analysis/validated")},
            {"stage": 4, "tool": "aicoe", "native_entrypoint": "python cli.py --input <transcript-dir> --stages 1 2 3 4 5", "input": str(run_dir / "aicoe/input"), "output": str(run_dir / "aicoe/runs")},
            {"stage": 5, "tool": "LLMCode", "native_entrypoint": "llmcode.coding.code_texts", "input": str(run_dir / "llmcode/input.csv"), "output": str(run_dir / "llmcode/coded.csv")},
            {"stage": 6, "tool": "socialscikit", "native_entrypoint": "socialscikit quantikit/qualikit", "input": str(run_dir / "socialscikit"), "output": str(run_dir / "socialscikit/project.json")},
        ],
        "notes": ["All stages receive stable document/segment IDs.", "No stage is run by default; model calls require explicit --execute.", "Plugin and AGPL license gates must be reviewed before any external deployment."],
    }


def execute(tool: str, run_dir: Path, model: str) -> int:
    run_dir.mkdir(parents=True, exist_ok=True)
    canonical = ROOT / "integrations" / "normalized" / "corpus.jsonl"
    if tool == "langextract":
        command = LangExtractAdapter().command(canonical, run_dir / "langextract/results.jsonl", model)
        return subprocess.call(command, cwd=ROOT)
    if tool == "docetl":
        adapter = DocETLAdapter(); return subprocess.call(adapter.command(ROOT / "integrations/pipelines/docetl.yaml"), cwd=ROOT, env=adapter.env())
    if tool == "aicoe":
        adapter = AICoEAdapter(); return subprocess.call(adapter.command(run_dir / "aicoe/input", model), cwd=adapter.path, env=adapter.env())
    if tool == "LLMCode":
        raise SystemExit("prepare integrations/runs/<id>/llmcode/input.csv and a coding instruction before executing LLMCode")
    if tool == "content-analysis-plugin":
        raise SystemExit("Content Analysis is an assistant skill; provide its native coded_data/codebook/manifest/summary files before validation")
    if tool == "socialscikit":
        adapter = SocialSciKitAdapter(); return subprocess.call(adapter.command(), cwd=adapter.path, env=adapter.env())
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
