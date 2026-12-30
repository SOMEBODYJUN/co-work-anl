#!/usr/bin/env python3
"""Build a portable research runtime with an optional reproducible quant study."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import zipfile

REPO = Path(__file__).resolve().parents[3]
MODULE = REPO / "research/A_rolling"
sys.path.insert(0, str(MODULE))
import knowledge as k
from refresh_context import pending_runs

RUNTIME_FILES = (
    "RUN_A.md", "research/A_rolling/SKILL.md", "research/A_rolling/knowledge.py",
    "research/A_rolling/packet.py", "research/A_rolling/refresh_context.py",
    "research/A_rolling/DATA_TOOLS.md", "research/A_rolling/context/RESEARCH_GUIDE.md",
    "research/A_rolling/prompts/main_orchestrator.md", "research/A_rolling/prompts/common.md",
    "research/A_rolling/prompts/researcher.md", "research/A_rolling/prompts/reviewer.md",
    "research/A_rolling/prompts/synthesis.md", "research/knowledge_transfer/06_现实推断操作.md",
    "research/knowledge_transfer/07_Claim判断传承.md", "research/quant_workflow/SKILL.md",
    "research/quant_workflow/prepare.py",
)

ENTRY = """# 开工入口

完整解压，将含本文件的目录交给本地Agent主控。A研究从research/A_rolling/SKILL.md及RUN_A.md接续；量化研究从research/quant_workflow/SKILL.md开始。使用宿主实际可用的独立研究和复核会话，配置与范围由当前任务给定。

先查实时状态：

```sh
python3 research/A_rolling/knowledge.py --db research/A_rolling/state/knowledge.sqlite status
python3 research/A_rolling/refresh_context.py --db research/A_rolling/state/knowledge.sqlite --mode startup
```

主控读取返回的read_now文件，再按RUN_A准备和调度当前项。Python工具使用3.10或更新版本的标准库，模型由Agent宿主真实调用。原文、评论和已提交知识都在数据库内。已有未完成研究在state/rounds中，搬迁后重新生成需要派发的输入包。
"""

AGENTS = """# 研究运行包

按用户当前任务选择A语义研究或量化研究。各自SKILL指向现行方法与操作入口；实时数据库与实际未完成目录给出接续位置。主控使用宿主真实的独立会话组织研究和复核，记录具体交付和修订。原件与历史版本保留，新认识按版本机制写入。

本包将方法、运行手册和数据协议分别保存，现有文章与评论通过knowledge.py查询。研究成果和断点在当前工作区持续保存。
"""


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--name", default="Research_Run")
    p.add_argument("--database", type=Path, default=MODULE / "state/knowledge.sqlite")
    p.add_argument("--workspace", type=Path, help="Source workspace for preserving unfinished relative paths")
    p.add_argument("--quant", type=Path, help="Completed standalone quantitative study directory")
    args = p.parse_args()
    destination = args.out.resolve()
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists():
        raise SystemExit("Choose an unused output path")
    db = args.database.resolve()
    workspace = args.workspace.resolve() if args.workspace else next(
        (p for p in db.parents if (p / "RUN_A.md").is_file()), REPO)
    with k.connect(db) as c:
        status = k.status(c)
        assert c.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
    mapping = [(REPO / name, Path(name)) for name in RUNTIME_FILES]
    mapping.append((db, Path("research/A_rolling/state/knowledge.sqlite")))
    pending_targets = []
    for folder_name in pending_runs(db, status["last_round"]):
        folder = Path(folder_name)
        try:
            target_folder = folder.relative_to(workspace)
        except ValueError:
            raise SystemExit("Prepared run lies outside the source workspace; specify its containing --workspace")
        pending_targets.append(target_folder)
        for source in sorted(folder.rglob("*")):
            if not source.is_file():
                continue
            relative = source.relative_to(folder)
            # Old input packages are regenerated at the destination. Keep only
            # the active research, its inputs and proposed report artifacts.
            if "packets" in relative.parts or "__pycache__" in relative.parts:
                continue
            if relative.parts[0] in {"input", "drafts", "reports"} or source.name in {
                "input.json", "research.md", "research.first.md", "review.md", "review.first.md",
                "decision.json", "research.checkpoint.json", "dispatch.jsonl", "main_review.md"}:
                mapping.append((source, target_folder / relative))
    if args.quant:
        quant = args.quant.resolve()
        if not quant.is_dir():
            raise SystemExit("Quant study directory not found")
        for source in sorted(quant.rglob("*")):
            if source.is_file() and not any(x in {"__pycache__", ".git"} for x in source.relative_to(quant).parts) and source.suffix != ".pyc":
                mapping.append((source, Path("quant_package") / source.relative_to(quant)))
    assert all(source.is_file() for source, _ in mapping)
    versions = {str(target): sha(source) for source, target in mapping}
    with tempfile.TemporaryDirectory(prefix="research-package-", dir=destination.parent) as temporary:
        root = Path(temporary) / args.name
        root.mkdir()
        for source, target in mapping:
            path = root / target
            path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, path)
            assert sha(path) == versions[str(target)]
        with k.connect(root / "research/A_rolling/state/knowledge.sqlite") as c:
            for relative in pending_targets:
                k.register_prepared(c, root / relative)
        entry = ENTRY + ("\n本次量化成果位于quant_package/，按其中的复算说明运行。\n" if args.quant else "")
        (root / "START_HERE.md").write_text(entry, encoding="utf-8")
        (root / "AGENTS.md").write_text(AGENTS, encoding="utf-8")
        files = sorted(x for x in root.rglob("*") if x.is_file())
        manifest = {"source_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO).decode().strip(),
                    "production_status": status, "files": [
                        {"path": x.relative_to(root).as_posix(), "bytes": x.stat().st_size, "sha256": sha(x)} for x in files]}
        (root / "PACKAGE_MANIFEST.json").write_text(k.dump(manifest) + "\n", encoding="utf-8")
        with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
            for file in sorted(x for x in root.rglob("*") if x.is_file()):
                archive.write(file, args.name + "/" + file.relative_to(root).as_posix())
    with zipfile.ZipFile(destination) as archive:
        assert archive.testzip() is None
    print(json.dumps({"zip": str(destination), "bytes": destination.stat().st_size,
                      "sha256": sha(destination), "files": len(files) + 1,
                      "last_round": status["last_round"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
