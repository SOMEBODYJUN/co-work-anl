#!/usr/bin/env python3
"""Package only the files needed to run and resume the current production A."""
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

# Explicit runtime dependencies: do not recursively include historical assets.
RUNTIME_FILES = (
    "RUN_A.md",
    "research/A_rolling/knowledge.py",
    "research/A_rolling/packet.py",
    "research/A_rolling/refresh_context.py",
    "research/A_rolling/DATA_TOOLS.md",
    "research/A_rolling/cognition_packet.md",
    "research/A_rolling/context/RESEARCH_GUIDE.md",
    "research/A_rolling/prompts/main_orchestrator.md",
    "research/A_rolling/prompts/common.md",
    "research/A_rolling/prompts/researcher.md",
    "research/A_rolling/prompts/reviewer.md",
    "research/A_rolling/prompts/synthesis.md",
    "research/knowledge_transfer/06_现实推断操作.md",
    "research/knowledge_transfer/07_Claim判断传承.md",
    "research/A_rolling/state/knowledge.sqlite",
)

ENTRY = """# 直接交给本地豆包开工

完整解压后，把含本文件、AGENTS.md与RUN_A.md的这一层作为工作目录，向本地主控发：

> 读取AGENTS.md和RUN_A.md，马上从现有生产断点接续方向A。先查status并运行refresh_context.py，分段读完返回的read_now文件，然后按RUN_A实际调度独立Research/Review会话，逐轮研究、复核、提交、读回和保存，直到status.coverage.done为true。不要重新建库、重做K0或按2000篇停止。先核对K135未完成现场，旧包保留，新packet按本地路径重建。中断时保存真实断点后继续，不启动B。

环境：Python 3.10或更新版本，只用标准库；独立模型会话由本地豆包/Agent宿主提供。Python工具本身不调用模型。RUN_A的shell示例可在Bash/WSL执行，或按实际宿主转换等价命令。

生产库：research/A_rolling/state/knowledge.sqlite。它已经包含全部2234篇文章、6254条评论、分类、语义、观点、报告和已提交轮归档，因此不再另带原文JSONL和旧轮文件副本。

交付断点：K134，K135未完成目录原样保留；剩余130篇复读与2089篇新文章，以实时status为准。本包没有预调查过程、旧轮工作目录、重复备份、旧导出、实验、审计或测试材料。直接使用这个包，不需要旧的57MB包。
"""

AGENTS = """# 方向A：当前生产接续

用户已要求本地直接开工并完成A真实剩余队列。先读START_HERE.md、RUN_A.md；按RUN_A查生产status，生成并分段阅读现行Main方法。本次制包/云端维护已结束，文档中的维护暂停不限制当前本地生产。B不启动。

数据库固定为research/A_rolling/state/knowledge.sqlite，现有未完成轮为state/rounds/K000135/。保留现场并按RUN_A恢复，移动后重新生成当前路径的packet；Review本次清单使用标准packets/review/。不初始化、不重建K0、不重复历史晋升、不把旧会话ID当在线。来源、现行知识及全部已提交归档均在数据库中，通过knowledge.py查询，不为包外历史文件停工。

Research/Review使用宿主真实独立上下文，两席首读先看原文并锁定判断，再读取当前知识，Review最后看Research稿。完整阅读正文与全部已采评论，区分主体、阶段、时间、事实声称与推断，主动找支持和反证，同时检查遗漏与越界。实际模型、会话、派工和交付如实记录。不能用同一上下文换角色冒称独立复核。

Main实质核查后顺序提交并读回，每次只一人写库。按RUN_A定期刷新现行方法、保存快照与导出。只在status.coverage.done为true时报告全量完成；额度或宿主中断要保留具体节点与剩余量，后续接续。本包没有Git工作区，按宿主实际方式保存，不要求GitHub Token。
"""


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--name", default="A_Run_20261229_K134")
    args = parser.parse_args()
    destination = args.out.resolve()
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists():
        raise SystemExit("Choose a new output filename; refusing to overwrite")
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO).decode().strip()
    with k.connect(MODULE / "state/knowledge.sqlite") as c:
        status = k.status(c)
        assert c.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
    assert status["last_round"] == 134, "Review the current unfinished round before building a later snapshot"
    unfinished = MODULE / "state/rounds/K000135"
    selected = [Path(name) for name in RUNTIME_FILES]
    selected.extend(p.relative_to(REPO) for p in sorted(unfinished.rglob("*")) if p.is_file())
    assert unfinished.is_dir()
    assert all((REPO / name).is_file() for name in selected)
    source_hashes = {str(name): sha(REPO / name) for name in selected}
    with tempfile.TemporaryDirectory(prefix="a-runtime-build-", dir=destination.parent) as temporary:
        staging = Path(temporary) / args.name
        staging.mkdir()
        for name in selected:
            target = staging / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(REPO / name, target)
            assert sha(target) == source_hashes[str(name)]
        for name, text in {"START_HERE.md": ENTRY, "AGENTS.md": AGENTS}.items():
            (staging / name).write_text(text, encoding="utf-8")
        payload = sorted(p for p in staging.rglob("*") if p.is_file())
        manifest = {"runtime_source_commit": head, "production_status": status,
                    "originals_and_committed_history": "Embedded in the unchanged production SQLite database",
                    "files": [{"path": p.relative_to(staging).as_posix(),
                               "bytes": p.stat().st_size, "sha256": sha(p)} for p in payload]}
        (staging / "PACKAGE_MANIFEST.json").write_text(k.dump(manifest) + "\n", encoding="utf-8")
        with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
            for p in sorted(staging.rglob("*")):
                if p.is_file():
                    archive.write(p, args.name + "/" + p.relative_to(staging).as_posix())
    assert all(sha(REPO / name) == source_hashes[str(name)] for name in selected)
    with zipfile.ZipFile(destination) as archive:
        assert archive.testzip() is None
    print(json.dumps({"zip": str(destination), "bytes": destination.stat().st_size,
                      "sha256": sha(destination), "files": len(manifest["files"]) + 1,
                      "production_K": status["last_round"], "coverage": status["coverage"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
