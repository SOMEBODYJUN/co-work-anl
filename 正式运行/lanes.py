#!/usr/bin/env python3
"""Split only the outstanding rolling queue. Each lane retains the full corpus."""
import argparse
from contextlib import closing
import json
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import tempfile

from rolling.research.A_rolling import knowledge as k
from research import profiles

ROOT = Path(__file__).resolve().parent
MODULE = Path("research/A_rolling")
DB = MODULE / "state/knowledge.sqlite"
IGNORE = shutil.ignore_patterns("state", "checkpoints", "export", "refreshes",
                                "__pycache__", "*.pyc", "PACKAGE_MANIFEST.json")


def _paths(number):
    k.require(type(number) is int and number > 0, "队号必须是正整数")
    name = f"rolling-{number}"
    path = Path("lanes") / name
    return {"id": name, "number": number, "root": path.as_posix(), "db": (path / DB).as_posix()}


def _plan(base, size):
    k.require(type(size) is int and size > 0, "每队数量必须是正整数")
    k.require(k.meta(base, "lane_assignment") is None, "分队需要未分片的基线库")
    seq = k.latest(base)
    k.require(seq >= 0, "缺少预调查基线")
    work = k.pending_work(base)
    lanes = [dict(_paths(n), items=work[start:start+size])
             for n, start in enumerate(range(0, len(work), size), 1)]
    return {"base_seq": seq, "lanes": lanes}


def plan(root=ROOT, size=200):
    with closing(k.connect(Path(root) / "rolling" / DB)) as base:
        base.execute("BEGIN")
        return _plan(base, size)


def _check(root, info, expected=None):
    task = k.load(root / info["root"] / "TASK.json")
    k.require(task["id"] == info["id"] and (expected is None or task == expected),
              f"{info['id']} 已有分配与当前计划不同，保留原现场")
    with closing(k.connect(root / info["db"])) as db:
        db.execute("BEGIN")
        k.require(k.meta(db, "lane_assignment") == task, f"{info['id']} 的任务与库不一致")
        return k.status(db), task


def init(root=ROOT, size=200, only=None):
    """Pin one source snapshot, verify existing lanes, then publish new ones atomically."""
    root = Path(root).resolve()
    target = root / "lanes"
    target.mkdir(exist_ok=True)
    with closing(k.connect(root / "rolling" / DB)) as base:
        base.execute("BEGIN")
        result = _plan(base, size)
        if only is not None:
            k.require(set(only) <= {row["number"] for row in result["lanes"]}, "队号超出分派范围")
        existing = {p.name for p in target.glob("rolling-*")}
        k.require(existing <= {row["id"] for row in result["lanes"]}, "已有队伍超出计划，保留原现场")
        todo = []
        for row in result["lanes"]:
            task = {"id": row["id"], "base_seq": result["base_seq"], "items": row["items"]}
            if row["id"] in existing:
                _check(root, row, task)
            elif only is None or row["number"] in only:
                todo.append(task)
        for task in todo:
            with tempfile.TemporaryDirectory(dir=target) as tmp:
                lane = Path(tmp) / task["id"]
                shutil.copytree(root / "rolling", lane, ignore=IGNORE)
                (lane / DB.parent / "rounds").mkdir(parents=True)
                with closing(sqlite3.connect(lane / DB)) as db:
                    base.backup(db)
                    with db:
                        db.execute("INSERT INTO meta VALUES ('lane_assignment',?)", (k.dump(task),))
                    k.require(db.execute("PRAGMA quick_check").fetchone()[0] == "ok", "分队快照校验失败")
                k.save(lane / "TASK.json", task)
                lane.rename(target / task["id"])
    return result


def status(root=ROOT, number=None):
    """Each corpus_coverage describes one database. Count the union separately."""
    root = Path(root).resolve()
    with closing(k.connect(root / "rolling" / DB)) as base:
        base.execute("BEGIN")
        seq = k.latest(base)
        pending = k.pending_work(base)
        corpus = k.corpus_coverage(base)
    if number is None:
        numbers = sorted(int(p.name.removeprefix("rolling-")) for p in (root / "lanes").glob("rolling-*"))
    else:
        numbers = [number]
    result = {"base_seq": seq, "lanes": []}
    assigned, completed = [], set()
    for n in numbers:
        info = _paths(n)
        state, task = _check(root, info)
        k.require(task["base_seq"] == seq, f"{info['id']} 基线版本不匹配")
        for key in ("last_round", "reading_progress", "coverage", "corpus_coverage"):
            info[key] = state[key]
        result["lanes"].append(info)
        assigned.extend(task["items"])
        completed.update((x["kind"], x["thread"]) for x in task["items"][:info["coverage"]["completed_units"]])
    if number is None:
        if profiles.load(root):
            expected = {row["number"]: row for row in k.load(root / "workspace.json")["lanes"]}
            for row in result["lanes"]:
                _, task = _check(root, row)
                k.require(row["number"] in expected and task["items"] == expected[row["number"]]["items"], "独立分队与固定分派不一致")
            result["unpublished_lanes"] = [row["id"] for row in expected.values() if row["number"] not in numbers]
        else:
            k.require(assigned == pending, "分队尚不完整或与基线不一致，请先核对 init")
        remaining = [x for x in pending if (x["kind"], x["thread"]) not in completed]
        articles = [x["thread"] for x in remaining if x["kind"] == "article"]
        count = corpus["remaining_articles"] - len(articles)
        corpus["covered_articles"] += count
        corpus["formal_articles"] += count
        corpus.update(k.coverage_counts(articles, len(remaining) - len(articles)))
        result["coverage"] = dict(corpus, scope="all_lanes")
    return result


def _tool(repo, script, *args):
    command = [sys.executable, "-B", repo / MODULE / script, "--db", repo / DB, *args]
    return json.loads(subprocess.check_output(command, cwd=repo, encoding="utf-8"))


def _nonempty(path):
    return path.is_file() and bool(path.read_text(encoding="utf-8").strip())


def _stage(run, kind):
    """Infer a document handoff, never a live session state."""
    article = kind in ("article", "revisit")
    if (run / "receipt.json").exists():
        # This input is newer than the DB head. A loose receipt cannot advance it.
        return "check_receipt"
    if (run / "packets/review/manifest.json").is_file():
        k.validate_research_immutable_after_review(run)
    if article and not _nonempty(run / "research.first.md"):
        return "research_first"
    draft = run / "research.md"
    if not draft.is_file() or "<!-- research-complete -->" not in draft.read_text(encoding="utf-8"):
        return "research_continue"
    k.validate_research_delivery(run, kind)
    if article and not _nonempty(run / "review.first.md"):
        return "review_first"
    if not _nonempty(run / "review.md") or not _nonempty(run / "decision.json"):
        return "review_continue"
    try:
        artifacts = k.read_artifacts(run)
        decision = json.loads(artifacts["decision.json"])
    except (FileNotFoundError, ValueError):
        return "review_continue"
    if not isinstance(decision.get("promotion_audit"), list):
        return "review_continue"
    if not (run / "packets/review/manifest.json").is_file():
        return "check_review_packet"
    return "main_review"


def _packet(repo, run, role, stage, prepare):
    """Keep old packets intact. Commit always checks the canonical review/ manifest."""
    packets = run / "packets"
    out = packets / role
    options = [out] if role == "review" else [out, *sorted(packets.glob("research-*"), reverse=True)]
    for folder in options:
        manifest = folder / "manifest.json"
        if not manifest.is_file():
            continue
        data = k.load(manifest)
        if (data.get("role") != role or data.get("stage") != stage or data.get("run") != str(run)
                or data.get("database", {}).get("absolute_path") != str(repo / DB)):
            continue
        files = [(folder / "context.md", data.get("packet_sha256"))]
        if stage == "formal":
            files.append((folder / "first_read.md", data.get("first_read", {}).get("sha256")))
        for group in ("prompt_sources", "cognition_sources", "run_files"):
            files.extend((repo / x["path"], x["sha256"]) for x in data[group])
        if all(path.is_file() and k.sha(path.read_bytes()) == digest for path, digest in files):
            return folder
    if not prepare:
        return None
    if out.exists():
        revision = 1
        while (packets / f"{role}-{revision}").exists():
            revision += 1
        spare = packets / f"{role}-{revision}"
        if role == "review":
            out.rename(spare)
        else:
            out = spare
    _tool(repo, "knowledge.py", "packet", "--repo", repo, "--run", run,
          "--role", role, "--stage", stage, "--out", out)
    return out


def entry(root, number, prepare=False):
    """Locate real work. Prepare an unstarted item without writing any seat's answers."""
    root = Path(root).resolve()
    info = status(root, number)["lanes"][0]
    repo = root / info["root"]
    state = repo / DB.parent

    def relative(path):
        return Path(path).relative_to(root).as_posix() if path else None

    seq = info["last_round"]
    attempts = []
    info["last_receipt"] = None
    for p in sorted((state / "rounds").glob("*/input.json")):
        current = k.load(p)["seq"]
        if current > seq:
            attempts.append(p.parent)
        elif current == seq and p.with_name("receipt.json").is_file():
            info["last_receipt"] = relative(p.with_name("receipt.json"))
    refresh = None
    if prepare:
        refresh = _tool(repo, "refresh_context.py", "--reason", "startup")["read_now"]
        if not attempts and not info["coverage"]["done"]:
            run = state / "rounds" / f"K{seq+1:06d}"
            _tool(repo, "knowledge.py", "prepare-round", "--out", run)
            attempts.append(run)
    else:
        for p in sorted((state / "refreshes").glob(f"K{seq:06d}_*.json"), reverse=True):
            data = k.load(p)
            if data["full_method_included"] and data["production_db"] == str(repo / DB):
                refresh = p.with_name(data["reader"])
                break
    info["refresh"] = relative(refresh)
    info["main_read_now"] = [relative(repo / n) for n in ("AGENTS.md", "START_HERE.md", "RUN_A.md", "TASK.json")]
    if refresh:
        info["main_read_now"].append(info["refresh"])
    info["unfinished"] = [relative(p) for p in attempts]
    run = attempts[0] if len(attempts) == 1 else None
    info.update(run=relative(run), first_read=None, read_now=[])
    if not run:
        if attempts:
            info["stage"] = "select_attempt"
            info["read_now"] = [relative(p / "input.json") for p in attempts]
        else:
            info["stage"] = "done" if info["coverage"]["done"] else "prepare"
            if info["last_receipt"]:
                info["read_now"].append(info["last_receipt"])
        return info

    inp = k.load(run / "input.json")
    k.require(inp["base"] == seq and inp["seq"] == seq+1, "未完成轮的 base 与当前数据库不一致")
    kind = inp["kind"]
    k.require(kind in ("article", "revisit", "synthesis"), "请核对当前轮类型")
    stage = info["stage"] = _stage(run, kind)
    if stage == "check_receipt":
        info["read_now"] = [relative(run / name) for name in ("input.json", "receipt.json")]
    elif stage in ("main_review", "check_review_packet"):
        files = ["input.json", "input/thread.md", "research.md", "review.md", "decision.json"]
        files.extend(x["file"] for x in k.load(run / "decision.json").get("reports", []) if "file" in x)
        files.append("main_review.md")
        info["read_now"] = [relative(run / name) for name in files if (run / name).is_file()]
    else:
        role, step = stage.split("_")
        folder = _packet(repo, run, role, "synthesis" if kind == "synthesis" else "formal", prepare)
        if folder:
            if step == "first":
                info["first_read"] = relative(folder / "first_read.md")
                info["read_now"] = [info["first_read"]]
            else:
                info["read_now"] = [relative(folder / "context.md")]
    if stage not in ("research_first", "review_first") and k.workspace_for(repo / DB):
        with k.common_catalog(repo / DB) as cat:
            info["common_knowledge"] = cat.index(limit=60)
    return info


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    commands = parser.add_subparsers(dest="cmd", required=True)
    for command in ("plan", "init"):
        commands.add_parser(command).add_argument("--size", type=int, default=200)
    commands.add_parser("status").add_argument("number", type=int, nargs="?")
    start = commands.add_parser("entry")
    start.add_argument("number", type=int)
    start.add_argument("--prepare", action="store_true")
    args = parser.parse_args()
    if args.cmd == "entry":
        return entry(args.root, args.number, args.prepare)
    if args.cmd == "status":
        return status(args.root, args.number)
    return (plan if args.cmd == "plan" else init)(args.root, args.size)


if __name__ == "__main__":
    try:
        print(k.dump(main()))
    except (OSError, ValueError, KeyError, sqlite3.Error, subprocess.CalledProcessError) as exc:
        sys.exit(f"滚雪球分队运行失败，{exc}")
