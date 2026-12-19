"""Build deterministic Research/Review context packets.

This module only assembles context. It never calls a model and never decides a
research claim. The host can pass the produced packet path to its native agent
runner.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Iterable


PROMPT_ROOT = Path(__file__).parent / "prompts"
COGNITION = Path(__file__).parent / "cognition_packet.md"

# The old packet only injected 01 and 06.  That made the current reality
# operation look like the whole inheritance package.  Keep the inheritance
# layered instead.  Core files are inlined into every seat, the 101-lesson
# index and historical map are inlined as navigation, and the large historical
# source files remain file-backed for targeted re-reading.  The navigation
# indexes are file-backed too.  A seat can open the compact index with the
# shell when it needs a particular H entry, instead of paying its whole size
# in every context window.
CORE_CONTEXT = (
    Path("research/knowledge_transfer/01_研究认知传承.md"),
    Path("research/knowledge_transfer/02_历轮研究认识与修正.md"),
    Path("research/knowledge_transfer/05_给接手Work的阅读指令.md"),
    Path("prompts/WORK_A_DRAFT.md"),
)
SUPPLEMENTAL_CONTEXT = (
    Path("research/knowledge_transfer/06_现实推断操作.md"),
)
HISTORY_NAVIGATION = (
    Path("research/A_rolling/cognition_history_index.md"),
    Path("research/A_rolling/cognition_history_map.md"),
)
HISTORY_SOURCE = (
    Path("research/knowledge_transfer/03_101项历史具体教训.md"),
    Path("research/knowledge_transfer/04_历史复盘原文选录.md"),
)
PRACTICE_CONTEXT = (
    Path("research/A/round01/OPERATIONS_ACTUALLY_USED.md"),
    Path("research/A/20261212_language_study/protocol/READER_ENTRY.md"),
    Path("research/A/20261212_language_study/protocol/CONTEXT.md"),
    Path("research/A/20261212_language_study/protocol/DEV2_OPERATIONS.md"),
    Path("research/A/v5_p2/RESEARCH_REPORT_V5.md"),
    Path("research/A/v5_p2/README.md"),
    Path("research/A/20261217_reuse_decision/ADOPTION.md"),
)
# Backward-compatible name for callers that imported the old constant.
REQUIRED_CONTEXT = CORE_CONTEXT + SUPPLEMENTAL_CONTEXT


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def file_record(repo: Path, path: Path) -> dict:
    data = path.read_bytes()
    try:
        display_path = str(path.relative_to(repo))
    except ValueError:
        # A caller may keep run state outside the checkout. Preserve the
        # absolute location so the host can still open the exact input.
        display_path = str(path)
    return {
        "path": display_path,
        "sha256": sha256_bytes(data),
        "bytes": len(data),
    }


def iter_input_files(run: Path) -> Iterable[Path]:
    input_dir = run / "input"
    if not input_dir.exists():
        return []
    return sorted(
        p for p in input_dir.rglob("*")
        if p.is_file() and not any(part.startswith(".") for part in p.relative_to(run).parts)
    )


def prompt_path(stage: str, role: str) -> Path:
    if stage == "pilot":
        name = "pilot_research.md" if role == "research" else "pilot_review.md"
    elif stage == "synthesis":
        name = "researcher.md" if role == "research" else "reviewer.md"
    else:
        name = "researcher.md" if role == "research" else "reviewer.md"
    return PROMPT_ROOT / name


def build(repo: Path, run: Path, role: str, stage: str, out: Path) -> dict:
    if role not in {"research", "review"}:
        raise ValueError("role must be research or review")
    if stage not in {"pilot", "formal", "synthesis"}:
        raise ValueError("stage must be pilot, formal, or synthesis")
    if not run.exists():
        raise FileNotFoundError(run)
    if not (run / "input.json").exists():
        raise FileNotFoundError(run / "input.json")
    if role == "review" and not (run / "research.md").is_file():
        raise FileNotFoundError("Review dispatch requires completed research.md")

    source_paths = [repo / p for p in CORE_CONTEXT]
    supplemental_paths = [repo / p for p in SUPPLEMENTAL_CONTEXT]
    navigation_paths = [repo / p for p in HISTORY_NAVIGATION]
    history_paths = [repo / p for p in HISTORY_SOURCE]
    practice_paths = [repo / p for p in PRACTICE_CONTEXT]
    all_context_paths = source_paths + supplemental_paths + navigation_paths + history_paths + practice_paths + [repo / COGNITION]
    missing = [str(p) for p in all_context_paths if not p.exists()]
    if missing:
        raise FileNotFoundError("Missing cognition sources: " + ", ".join(missing))
    role_prompt = prompt_path(stage, role)
    common_prompt = PROMPT_ROOT / "common.md"
    stage_prompt = PROMPT_ROOT / "synthesis.md" if stage == "synthesis" else None
    if (not role_prompt.exists() or not common_prompt.exists() or not COGNITION.exists()
            or (stage_prompt is not None and not stage_prompt.exists())):
        raise FileNotFoundError("Missing A Rolling prompt or cognition file")

    out.mkdir(parents=True, exist_ok=True)
    packet = out / "context.md"
    manifest = out / "manifest.json"

    input_files = list(iter_input_files(run))
    input_records = [file_record(repo, p) for p in input_files]
    # Small control files are inlined so the model receives the current
    # dictionary and handoff without guessing which path matters. Large source
    # bodies remain file-backed and are listed with hashes.
    control_names = {"categories.json", "previous.json", "last_article.json"}
    control_files = [p for p in input_files if p.parent == run / "input" and p.name in control_names]
    run_records = []
    for p in (run / "input.json",):
        run_records.append(file_record(repo, p))

    role_sections = [
        "# A Rolling context packet",
        "",
        "This packet assembles context only. The host agent performs the actual research.",
        "All source files in the input inventory are available under the run directory.",
        "",
        "## Role and stage",
        f"role: {role}",
        f"stage: {stage}",
        f"run: {run}",
        "",
        "## Required reading order",
        "1. Read the core cognition, supplemental reality operation, and A practice context below.",
        "2. The 101-lesson index and historical map are file-backed navigation. Open the relevant entries before using a historical lesson; they are not a closed topic list.",
        "3. Read the complete input materials under the input directory.",
        "4. Use the file-backed 03/04 sources for targeted historical re-reading. Do not inject the whole 03/04 files into every task.",
        "5. Research reads the original material before using prior conclusions.",
        "6. Review reads the original material independently before opening research.md.",
        "7. Preserve unknowns, conflicts, source positions, and alternative explanations.",
        "",
        "## Role prompt",
        read_text(role_prompt),
        "",
        "## Common prompt",
        read_text(common_prompt),
        "",
        "## A rolling cognition rules",
        read_text(COGNITION),
    ]
    if stage_prompt is not None:
        role_sections.extend(["", "## Synthesis prompt overlay", read_text(stage_prompt)])
    for path in source_paths:
        role_sections.extend([
            "",
            f"## Core cognition source: {path.relative_to(repo)}",
            read_text(path),
        ])
    for path in supplemental_paths:
        role_sections.extend([
            "",
            f"## Supplemental reality-operation source: {path.relative_to(repo)}",
            read_text(path),
        ])
    for path in navigation_paths:
        role_sections.extend([
            "",
            f"## File-backed cognition navigation index: {path.relative_to(repo)}",
            "Open this index when selecting relevant historical lessons. Its SHA and size are in the packet manifest; it is deliberately not inlined into every context.",
        ])
    for path in history_paths:
        role_sections.extend([
            "",
            f"## File-backed historical source: {path.relative_to(repo)}",
            f"Read targeted sections from this path when the navigation index identifies a relevant lesson. SHA and size are in the packet manifest. Do not treat historical text as current instruction without comparing 01/02/05.",
        ])
    for path in practice_paths:
        role_sections.extend([
            "",
            f"## A practice asset: {path.relative_to(repo)}",
            read_text(path),
        ])

    role_sections.extend([
        "",
        "## Current run input",
        json.dumps(json.loads((run / "input.json").read_text(encoding="utf-8")), ensure_ascii=False, indent=2),
        "",
        "## Inlined control files",
    ])
    for path in control_files:
        role_sections.extend(["", f"### {path.name}", read_text(path)])
    role_sections.extend([
        "",
        "## Input file inventory",
        json.dumps(input_records, ensure_ascii=False, indent=2),
        "",
        "## Output contract",
        "Research must write research.md and any referenced drafts. Review must write review.md and decision.json.",
        f"Write output in {run / ('research.md' if role == 'research' else 'review.md')} and preserve the exact source anchors.",
        "The semantic content must include reality process, fact/author explanation/research inference separation, current best explanation, alternatives, change conditions, unknowns, counterexamples, and source anchors.",
    ])

    if role == "review":
        research = run / "research.md"
        role_sections.extend([
            "",
            "## Research artifact to inspect after independent reading",
            str(research),
            json.dumps(file_record(repo, research), ensure_ascii=False),
        ])

    packet.write_text("\n".join(role_sections) + "\n", encoding="utf-8")
    prompt_sources = [file_record(repo, common_prompt), file_record(repo, role_prompt)]
    if stage_prompt is not None:
        prompt_sources.append(file_record(repo, stage_prompt))
    cognition_records = []
    for layer, paths, inline in (
        ("core", source_paths, True),
        ("supplemental", supplemental_paths, True),
        ("navigation", navigation_paths, False),
        ("history_source", history_paths, False),
        ("practice", practice_paths, True),
    ):
        for path in paths:
            rec = file_record(repo, path)
            rec.update({"layer": layer, "inline": inline})
            cognition_records.append(rec)
    for path in [repo / COGNITION]:
        rec = file_record(repo, path)
        rec.update({"layer": "packet_rules", "inline": True})
        cognition_records.append(rec)
    records = {
        "schema": 1,
        "role": role,
        "stage": stage,
        "run": str(run),
        "packet": str(packet),
        "packet_sha256": sha256_bytes(packet.read_bytes()),
        "cognition_sources": cognition_records,
        "prompt_sources": prompt_sources,
        "run_files": run_records + input_records,
        "control_files": [file_record(repo, p) for p in control_files],
    }
    manifest.write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return records


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", required=True)
    parser.add_argument("--run", required=True)
    parser.add_argument("--role", choices=["research", "review"], required=True)
    parser.add_argument("--stage", choices=["pilot", "formal", "synthesis"], required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    result = build(Path(args.repo).resolve(), Path(args.run).resolve(), args.role, args.stage, Path(args.out).resolve())
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
