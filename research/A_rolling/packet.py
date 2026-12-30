"""Deterministically assemble portable, file-backed Research/Review packets.

No model call, database connection, research decision, or runtime orchestration
occurs here. All active instructions are loaded from the requested checkout on
every build. Historical source text remains available in the local archive.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shlex
import re
import sqlite3
from pathlib import Path
from typing import Iterable

MODULE_PATH = Path("research/A_rolling")
REALITY_TRANSFER = Path("research/knowledge_transfer/06_现实推断操作.md")
CLAIM_TRANSFER = Path("research/knowledge_transfer/07_Claim判断传承.md")
CONTROL_NAMES = {
    "categories.json", "categories_index.json", "previous.json", "last_article.json",
    "pilot_previous.json", "k0_semantic_records.json", "k0_claims.json",
    "k0_claim_reports_manifest.json", "k0_claim_history.json",
    "semantic_records.json", "semantic_index.json", "current_claims.json", "claim_history.json",
    "report_manifest.json", "validation_boundary.json",
}
CONTROL_INLINE_LIMIT = 8192


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def resolve_path(repo: Path, path: Path) -> Path:
    path = Path(path).expanduser()
    return (path if path.is_absolute() else repo / path).resolve()


def file_record(repo: Path, path: Path) -> dict:
    path = path.resolve()
    digest = hashlib.sha256()
    size = 0
    with path.open("rb") as source:
        for part in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(part)
            size += len(part)
    try:
        display_path = path.relative_to(repo).as_posix()
    except ValueError:
        display_path = str(path)
    return {
        "path": display_path,
        "absolute_path": str(path),
        "sha256": digest.hexdigest(),
        "bytes": size,
    }


def validate_research_checkpoint_prefix(run: Path) -> dict | None:
    """Reject a Research file whose Main-created checkpoint was overwritten."""
    meta_path = run / "research.checkpoint.json"
    if not meta_path.is_file():
        # Historical runs predate the sidecar. New prepared runs always have it.
        return
    meta = json.loads(read_text(meta_path))
    artifact = run / "research.md"
    if not artifact.is_file():
        raise FileNotFoundError(artifact)
    size = int(meta.get("prefix_bytes", 0))
    actual = sha256_bytes(artifact.read_bytes()[:size])
    if actual != meta.get("prefix_sha256"):
        raise ValueError(
            "Research checkpoint prefix was overwritten; stop and diagnose before Review dispatch"
        )
    return {
        "path": str(meta_path),
        "research_path": str(artifact),
        "prefix_bytes": size,
        "prefix_sha256": str(meta.get("prefix_sha256")),
    }


def validate_research_references(research_path: Path, db: Path) -> dict:
    """Resolve source/report anchors before a Research draft reaches Review."""
    text = read_text(research_path)
    source_refs = re.findall(r"\[src:([^\]\n]+)\]", text)
    report_refs = re.findall(r"\[report:([^\]\n]+)\]", text)
    with sqlite3.connect(f"file:{db}?mode=ro", uri=True) as conn:
        blocks = {row[0] for row in conn.execute("SELECT id FROM blocks")}
        reports = {(row[0], int(row[1])) for row in conn.execute("SELECT id, version FROM reports")}
    missing_sources = sorted({ref for ref in source_refs if ref not in blocks})
    missing_reports = []
    for ref in report_refs:
        match = re.fullmatch(r"([^@]+)@(\d+)", ref)
        if not match or (match.group(1), int(match.group(2))) not in reports:
            missing_reports.append(ref)
    if missing_sources or missing_reports:
        raise ValueError(
            "Research contains unresolved references; stop before Review: "
            + json.dumps({"sources": missing_sources, "reports": sorted(set(missing_reports))}, ensure_ascii=False)
        )
    return {"source_refs": len(source_refs), "report_refs": len(report_refs)}


def iter_input_files(run: Path) -> Iterable[Path]:
    input_dir = run / "input"
    if not input_dir.is_dir():
        return []
    return sorted(
        p for p in input_dir.rglob("*")
        if p.is_file() and not any(part.startswith(".") for part in p.relative_to(run).parts)
    )


def prompt_path(stage: str, role: str, module_root: Path | None = None) -> Path:
    root = module_root if module_root is not None else Path(__file__).resolve().parent
    if stage == "promotion":
        name = f"claim_{role}.md"
    else:
        name = f"pilot_{role}.md" if stage == "pilot" else (
        "researcher.md" if role == "research" else "reviewer.md"
        )
    return root / "prompts" / name


def _inventory(repo: Path, run: Path, paths: Iterable[Path]) -> list[dict]:
    result = []
    for path in paths:
        record = file_record(repo, path)
        record["run_relative_path"] = path.relative_to(run).as_posix()
        result.append(record)
    return result


def _query_entry(module: Path, repo: Path, run: Path, db: Path, role: str) -> str:
    return "\n".join([
        "## Exact tool commands", "```sh", f"cd {shlex.quote(str(repo))}",
        "read_ar() { python3 " + shlex.quote(str(module / 'knowledge.py')) +
        " --db " + shlex.quote(str(db)) + " --read-log " +
        shlex.quote(str(run / (role + '.reads.jsonl'))) + ' "$@"; }',
        "```", "查询语法与增量格式：" + str(module / "DATA_TOOLS.md"),
    ])


def _methods(repo: Path, module: Path) -> tuple[str, list[dict]]:
    texts = []
    records = []
    for path, layer in ((module / "context/RESEARCH_GUIDE.md", "core_guide"),
                        (repo / REALITY_TRANSFER, "reality_inference_transfer"),
                        (repo / CLAIM_TRANSFER, "claim_judgment_transfer"),
                        (module / "prompts/common.md", "common_method")):
        texts.extend(["# " + path.name, read_text(path)])
        records.append(dict(file_record(repo, path), layer=layer, inline=True))
    return "\n\n".join(texts), records


def _archives(repo: Path, module: Path) -> tuple[list[dict], list]:
    data = json.loads(read_text(module / "context/archives_manifest.json"))
    entries = []
    for entry in data["archives"]:
        path = resolve_path(repo, Path(entry["path"]))
        item = file_record(repo, path)
        if item["sha256"] != entry["sha256"] or item["bytes"] != entry["bytes"]:
            raise ValueError("Bundled historical archive changed: " + str(path))
        entries.append(dict(item, layer="archive", inline=False))
    return entries, data.get("unavailable_full_sources", [])


def build(repo: Path, run: Path, role: str, stage: str, out: Path, db: Path | None = None) -> dict:
    if role not in {"research", "review"} or stage not in {"pilot", "formal", "synthesis", "promotion"}:
        raise ValueError("Unknown role or stage")
    repo = Path(repo).expanduser().resolve()
    run = resolve_path(repo, run)
    out = resolve_path(repo, out)
    module = repo / MODULE_PATH
    db_origin = "explicit" if db is not None else "package_default"
    db = resolve_path(repo, db if db is not None else MODULE_PATH / "state/knowledge.sqlite")
    if not db.is_file():
        raise FileNotFoundError("Research database is missing; provide --db: " + str(db))
    inputs = json.loads(read_text(run / "input.json"))
    if not isinstance(inputs, dict):
        raise ValueError("input.json must contain an object")
    phase = inputs.get("phase") or ("claim_promotion" if inputs.get("kind") == "promotion" else
                                   "pilot" if inputs.get("kind") == "pilot" else "formal")
    article = stage == "formal" and inputs.get("kind") in {"article", "revisit"}
    historical = stage in {"pilot", "promotion"}
    research = run / "research.md"
    checkpoint = reference = None
    if role == "review":
        if not research.is_file() or not read_text(research).strip():
            raise FileNotFoundError("Review dispatch requires completed, nonempty research.md")
        if stage in {"formal", "synthesis"}:
            from knowledge import validate_formal_research_marker
            checkpoint = validate_research_checkpoint_prefix(run)
            validate_formal_research_marker(read_text(research))
            reference = validate_research_references(research, db)
    input_files = list(iter_input_files(run))
    if not input_files:
        raise FileNotFoundError("Prepared input directory contains no reading materials")
    if not historical:
        input_files = [p for p in input_files if "previous" not in p.relative_to(run / "input").parts]
    original_paths = [p for p in input_files if p.name == "thread.md"]
    selected_reports = [p for p in input_files if p.is_relative_to(run / "input/reports")]
    control_files = [p for p in input_files if p.parent == run / "input" and p.name in CONTROL_NAMES]
    controls = [dict(r, inline=False) for r in _inventory(repo, run, control_files)]
    methods, cognition = _methods(repo, module)
    role_path = prompt_path(stage, role, module)
    prompt_paths = [module / "prompts/common.md", role_path]
    header = ["# A研究任务", f"role: {role}", f"stage: {stage}", f"phase: {phase}",
              f"本轮目录：{run}", f"任务：{inputs.get('question') or inputs.get('task') or inputs.get('thread') or stage}",
              f"任务输入：{run / 'input.json'}"]
    query = _query_entry(module, repo, run, db, role)
    first_path = out / "first_read.md"
    first = None
    if article:
        first = [*header, "## 独立原读", methods,
                 "为理解材料自身的过程，先通读下列标题、正文与全部评论，再用source/author及block/thread查关联原件。"
                 "在已知事实和初步解释之间留出区分，记录真正值得继续研究的问题。材料只支持局部用途时，就保存该用途及依据。",
                 *[str(p) for p in original_paths], query,
                 f"将独立理解、关联原件与初步判断写到 {run / (role + '.first.md')}，返回Main接续研究。"]
    sections = [*header]
    if article:
        sections.append("## 本席续派\n继承同一会话已经形成的理解与方法。新会话恢复时，先加载 " +
                        str(first_path) + " 与 " + str(run / (role + '.first.md')) + " 中该席已有工作。")
    else:
        sections.append(methods)
    sections.extend(["## 本阶段工作", read_text(role_path)])
    if stage == "synthesis":
        synth_prompt = module / "prompts/synthesis.md"
        prompt_paths.append(synth_prompt)
        sections.extend(["## Synthesis prompt overlay", read_text(synth_prompt),
                         "选定报告版本：", *[str(p) for p in selected_reports]])
    elif article:
        sections.extend(["## 知识入口",
                         "从观点标题和分类路由寻找与本轮有关的认识，完整回读采用的报告与原始依据；"
                         "语义索引包括未分类线索，可按问题查询具体记录。",
                         str(run / "input/current_claims.json"), str(run / "input/categories_index.json"),
                         "可按问题展开：" + str(run / "input/semantic_index.json")])
        if (run / "input/k0_semantic_records.json").is_file():
            sections.append("本轮另有初始基线，按需要追溯：" + str(run / "input/k0_semantic_records.json"))
    else:
        sections.extend(["## 准备材料", *[str(p) for p in input_files]])
    sections.append(query)
    deferred = []
    if role == "review":
        paths = [research] + sorted(p for p in (run / "drafts").rglob("*") if p.is_file())
        deferred = _inventory(repo, run, paths)
        sections.extend(["## Research artifact to inspect after independent reading",
                         "在review.md留下独立的知识对照后，打开：", *[str(p) for p in paths],
                         "交付：" + str(run / "review.md") + "、" + str(run / "decision.json") +
                         "；实际论文定稿放在本轮reports/或采用已有草稿。"])
    else:
        sections.extend(["## 交付", str(research), "论证草稿：" + str(run / "drafts"),
                         "完成研究稿后由程序转换交付状态：", "```sh",
                         "python3 " + shlex.quote(str(module / "knowledge.py")) + " --db " +
                         shlex.quote(str(db)) + " finish-research --run " + shlex.quote(str(run)), "```"])
    archive_records, unavailable = ([], [])
    previous = []
    if historical:
        archive_records, unavailable = _archives(repo, module)
        previous_paths = [p for p in input_files if "previous" in p.relative_to(run / "input").parts]
        previous_paths += sorted(p for p in (run / "previous").rglob("*") if p.is_file())
        previous = _inventory(repo, run, previous_paths)
        sections.extend(["## 历史准备材料", *[str(p) for p in previous_paths]])
        for path in control_files:
            if path.stat().st_size <= CONTROL_INLINE_LIMIT:
                sections.extend(["## " + path.name, read_text(path)])
                next(r for r in controls if r["run_relative_path"] == path.relative_to(run).as_posix())["inline"] = True
        if inputs.get("phase") == "pilot_consolidation":
            sections.append("## Pilot consolidation input\n按已完成样本汇合初始词典。")
    out.mkdir(parents=True, exist_ok=True)
    packet_path = out / "context.md"
    packet_path.write_text("\n\n".join(sections) + "\n", encoding="utf-8")
    result = {
        "schema": 3, "role": role, "stage": stage, "phase": phase, "repo": str(repo), "run": str(run),
        "packet": str(packet_path), "packet_sha256": sha256_bytes(packet_path.read_bytes()),
        "database": dict(file_record(repo, db), selection=db_origin),
        "prompt_sources": [file_record(repo, p) for p in prompt_paths],
        "cognition_sources": cognition + archive_records, "claim_transfer": file_record(repo, repo / CLAIM_TRANSFER),
        "reality_transfer": file_record(repo, repo / REALITY_TRANSFER), "unavailable_full_history": unavailable,
        "run_files": [file_record(repo, run / "input.json")] + _inventory(repo, run, input_files),
        "control_files": controls, "previous_sources": previous, "deferred_research_artifacts": deferred,
        "research_checkpoint_guard": checkpoint, "research_reference_guard": reference,
    }
    if first is not None:
        first_path.write_text("\n\n".join(first) + "\n", encoding="utf-8")
        result["first_read"] = file_record(repo, first_path)
    (out / "manifest.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return result


def delivery(result: dict) -> dict:
    """Model-facing entry points; the complete machine record stays on disk."""
    brief = {k: result[k] for k in ("role", "stage", "phase", "packet")}
    brief["manifest"] = str(Path(result["packet"]).with_name("manifest.json"))
    brief["database"] = {"absolute_path": result["database"]["absolute_path"]}
    if result.get("first_read"):
        brief["first_read"] = result["first_read"]["absolute_path"]
    return brief


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("repo", "run", "role", "stage", "out"):
        parser.add_argument("--" + name, required=True)
    parser.add_argument("--db")
    parser.add_argument("--verbose", action="store_true", help="Print full machine manifest")
    args = parser.parse_args()
    result = build(Path(args.repo), Path(args.run), args.role, args.stage, Path(args.out),
                   db=Path(args.db) if args.db else None)
    print(json.dumps(result if args.verbose else delivery(result), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
