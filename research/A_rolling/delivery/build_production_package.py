#!/usr/bin/env python3
"""Build the standalone A production continuation package, without running A."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import zipfile

REPO = Path(__file__).resolve().parents[3]
MODULE = REPO / "research/A_rolling"
sys.path.insert(0, str(MODULE))
import knowledge as k

EXCLUDED = {"checkpoints", "export", "experiments", "validation", "__pycache__"}

ENTRY = """# A生产包：直接接续

本包包含最新修复的方法、全部原始文章和已采评论、生产知识库、已提交轮归档、K135未完成现场及认知原文。主入口是RUN_A.md。包内Python工具只处理资料与状态；研究由你本地的豆包/Agent宿主实际调用独立会话完成。

1. 完整解压，进入含本文件、AGENTS.md和RUN_A.md的这一层；不要只取prompts文件夹。
2. 用Python 3.10或更新版本执行`python verify_package.py`。该命令核对交付文件哈希、数据库完整性与真实进度，不推进研究、不写生产库。工具只用Python标准库，无需pip安装。
3. 让本地豆包的主控打开此目录，读取AGENTS.md与RUN_A.md，然后按RUN_A.md组装并分段阅读现行方法、核实际断点、独立派发两席、逐轮提交。Windows可使用宿主的Bash/WSL运行RUN_A的shell示例；也可按实际宿主改用等价Python命令，保持参数与数据路径。

可直接交给本地主控：

> 本目录是方向A的生产接续包。先读AGENTS.md、START_HERE.md和RUN_A.md，运行verify_package.py核交付基线，再查生产status并组装现行方法。按RUN_A接续K135未完成现场或另建保留原现场的新尝试；重建当前位置的packet。用宿主真实的独立Research/Review会话，逐篇完整读正文与评论、检索反证、实质复核、真实落库和读回，直到status.coverage.done为true。不要初始化、重做K0、冒充旧会话在线、覆盖旧稿，或到2000篇就停。B不随之启动。若额度或宿主中断，保存真实断点和剩余量，下一会话接续。

## 交付基线与恢复

生产已到K134，正式完成131篇；预调查14篇已覆盖。剩余130篇复读与2089篇新文章，以实际status为准。生产库在`research/A_rolling/state/knowledge.sqlite`，K135未完成目录在`research/A_rolling/state/rounds/K000135/`。旧packet中的绝对路径是历史记录，搬迁后不得直接执行；按RUN_A保留旧包并重建当前路径的输入包。

Research与Review可以使用同一个实际模型，但必须有相互隔离的上下文；Python不会自动调用豆包。若宿主没有独立会话功能，应如实说明，不以同一对话换角色代替独立复核。

verify_package只用于未修改的交付基线；开始生产后，数据库和轮目录会合法变化，不要再把这些变化误判为下载损坏。运行中使用RUN_A的backup/status/export保存断点。

## 包的范围

保留原生产库、全部state轮文件、pilot历史、现行工具与提示词、认知原文、原始语料与导入旧研究。未携带独立验证库、对比实验、重复历史快照和旧导出；这些不是当前生产起点。历史审计只供维护追溯，不作为两席独立首读答案。

根AGENTS.md与README.md是本独立包的接续入口；仓库原版入口保存在package_provenance/repository/。其余源文件按PACKAGE_MANIFEST.json逐一列明并保留字节。本包不含Git凭据或Token；本地研究运行无需GitHub Token。
"""

AGENT_ENTRY = """# A生产接续任务

本包的当前任务是用本地宿主把A的实际剩余队列处理完。先读START_HERE.md与RUN_A.md，核对PACKAGE_INFO.json和实时生产status，然后生成并分段阅读现行Main方法。当前入口优先于历史原稿、审计、pilot和原仓库入口中的旧暂停、单轮或2000篇范围。B保持暂停。

生产数据库固定为research/A_rolling/state/knowledge.sqlite。不要初始化、重建K0、重复晋升或使用验证库作为起点。保留原文、既有数据库版本与K135未完成现场；搬迁后重新生成当前路径的packet，按RUN_A处理旧包归档及Review标准清单路径。程序不会自动调用模型。

Main、Research、Review按现行角色任务工作。Research/Review必须由宿主真实独立上下文承担，首读先看原文并锁定判断，再接续读取当前知识，Review最后看Research稿。真实记录模型、会话、派工与交付，不虚报供应商、独立性或阅读。每篇完整读正文与全部已采评论，区分主体、项目、阶段、时间、声称与推断，主动查证支持和反证；同时检查遗漏与越界，不强凑Claim。

Main做实质回查后顺序提交并读回；一人写库，不能用空增量跳篇。按RUN_A定期重读现行方法并保存快照和导出。以status.coverage.done为全量阅读结束条件；中断时保存真实节点、已完成量和剩余量。结构测试与阅读覆盖不等于所有研究结论已正确。

本包没有Git工作区。用户已授权本地A生产接续所需的文件与数据库增量；按宿主实际保存方式保留版本与断点。研究席不因包内维护档案与仓库历史说明而读取旧轮答案。原仓库AGENTS仅在package_provenance/repository/供维护追溯，不要求为本包补齐无关项目。
"""

VERIFY = '''"""Verify the untouched delivered package without writing to production."""
import hashlib
import json
from pathlib import Path
import sqlite3
import sys

def main():
    if sys.version_info < (3, 10):
        raise SystemExit("需要Python 3.10或更新版本")
    root = Path(__file__).resolve().parent
    manifest = json.loads((root / "PACKAGE_MANIFEST.json").read_text(encoding="utf-8"))
    bad = []
    for item in manifest["files"]:
        p = root / item["path"]
        if not p.is_file() or p.stat().st_size != item["bytes"] or hashlib.sha256(p.read_bytes()).hexdigest() != item["sha256"]:
            bad.append(item["path"])
    if bad:
        raise SystemExit("交付基线已有缺失或变化（开始生产后的合法变化也会触发）：" + json.dumps(bad, ensure_ascii=False))
    module = root / "research/A_rolling"
    sys.path.insert(0, str(module))
    import knowledge as k
    with k.connect(module / "state/knowledge.sqlite") as c:
        integrity = c.execute("PRAGMA integrity_check").fetchone()[0]
        status = k.status(c)
    if integrity != "ok":
        raise SystemExit(integrity)
    print(json.dumps({"package_files_verified": len(manifest["files"]), "integrity": integrity,
                      "production_K": status["last_round"], "coverage": status["coverage"],
                      "next_step": "请本地主控读取AGENTS.md与RUN_A.md后实际派发独立会话；本检查未运行模型或推进A。"}, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
'''


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def selected_files():
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=REPO).decode().split("\0")
    selected = []
    for name in tracked:
        if not name:
            continue
        if name.startswith("research/A_rolling/"):
            if Path(name).parts[2] in EXCLUDED:
                continue
            selected.append(name)
        elif name.startswith(("research/knowledge_transfer/", "data/sources/")) or name in {
            "RUN_A.md", "research/next_stage/A01/claims.jsonl", "research/A/v5_p2/research/mechanism_cards.jsonl"
        }:
            selected.append(name)
    # Allow the first build before this new packaging helper has been committed.
    selected.append(Path(__file__).relative_to(REPO).as_posix())
    return sorted(set(selected))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--name", default="A_Production_20261229_K134")
    args = parser.parse_args()
    destination = args.out.resolve()
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists():
        raise SystemExit("Choose a new output filename; refusing to overwrite")
    selected = selected_files()
    missing = [name for name in selected if not (REPO / name).is_file()]
    if missing:
        raise SystemExit("Missing source files: " + json.dumps(missing, ensure_ascii=False))
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO).decode().strip()
    with k.connect(MODULE / "state/knowledge.sqlite") as c:
        status = k.status(c)
        assert c.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
    with tempfile.TemporaryDirectory(prefix="a-production-build-", dir=destination.parent) as temporary:
        staging = Path(temporary) / args.name
        staging.mkdir()
        source_records = []
        for name in selected:
            source = REPO / name
            target = staging / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
            assert sha(source) == sha(target)
            source_records.append({"path": name, "sha256": sha(source)})
        provenance = staging / "package_provenance/repository"
        provenance.mkdir(parents=True)
        for name in ("AGENTS.md", "README.md", "FILE_MANIFEST.csv", "prompts/CURRENT_DECISIONS.md"):
            target = provenance / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(REPO / name, target)
        for name, content in {"START_HERE.md": ENTRY, "README.md": ENTRY,
                              "AGENTS.md": AGENT_ENTRY, "verify_package.py": VERIFY}.items():
            (staging / name).write_text(content, encoding="utf-8")
        info = {"name": args.name, "runtime_source_commit": head, "production_status": status,
                "database": "research/A_rolling/state/knowledge.sqlite",
                "unfinished_round": "research/A_rolling/state/rounds/K000135",
                "runtime_requirements": "Python >=3.10, standard library; local agent host with independent sessions",
                "scope": "Production continuation, not a model runner or a newly completed corpus",
                "excluded_module_directories": sorted(EXCLUDED), "source_files": source_records}
        (staging / "PACKAGE_INFO.json").write_text(k.dump(info) + "\n", encoding="utf-8")
        payload = sorted(p for p in staging.rglob("*") if p.is_file())
        manifest = {"schema": 1, "files": [
            {"path": p.relative_to(staging).as_posix(), "bytes": p.stat().st_size, "sha256": sha(p)}
            for p in payload]}
        (staging / "PACKAGE_MANIFEST.json").write_text(k.dump(manifest) + "\n", encoding="utf-8")
        with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
            for p in sorted(staging.rglob("*")):
                if p.is_file():
                    archive.write(p, args.name + "/" + p.relative_to(staging).as_posix())
    with zipfile.ZipFile(destination) as archive:
        assert archive.testzip() is None
    print(json.dumps({"zip": str(destination), "bytes": destination.stat().st_size,
                      "sha256": sha(destination), "payload_files": len(manifest["files"]),
                      "production_K": status["last_round"], "coverage": status["coverage"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
