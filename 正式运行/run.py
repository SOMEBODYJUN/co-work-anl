#!/usr/bin/env python3
"""Local entry points for rolling lanes and the research workspace."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import sqlite3
import subprocess
import sys
import shutil
import tempfile
from contextlib import ExitStack, closing
from research import profiles

ROOT = Path(__file__).resolve().parent


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def output(value):
    print(json.dumps(value, ensure_ascii=False, indent=2))


def lane_module(root):
    spec = importlib.util.spec_from_file_location("formal_lanes", root / "lanes.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def invoke(root, script, args, capture=False):
    return subprocess.run([sys.executable, str(root / script), "--root", str(root), *args],
                          cwd=root, capture_output=capture, text=True, check=capture)


def configure(root, size, researchers=None, only=None):
    if researchers is not None and (type(researchers) is not int or researchers < 1):
        raise ValueError("Researcher count must be a positive integer")
    assignment = lane_module(root).init(root, size=size, only=only)
    config = {"schema": 1, "base_seq": assignment["base_seq"],
              "base_db": "rolling/research/A_rolling/state/knowledge.sqlite",
              "method_root": "rolling", "source_commit": read(root / "SOURCE.json")["source_commit"],
              "researcher_registration": "open", "lanes": assignment["lanes"]}
    path = root / "workspace.json"
    if path.exists():
        old = read(path)
        old.pop("researchers", None)
        old["researcher_registration"] = "open"
        if old != config:
            raise ValueError("Existing workspace has a different assignment")
    path.write_text(json.dumps(config, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return config


def enter(root, role):
    profiles.check_role(root, role)
    name = re.sub(r"\s+", "", role)
    rolling = re.fullmatch(r"(?:滚雪球|rolling-?)(\d+)", name)
    researcher = re.fullmatch(r"(?:研究者|researcher-?)(\d+)", name)
    if rolling:
        return {"role": f"滚雪球{rolling.group(1)}", "save_paths": profiles.save_paths(root),
                **lane_module(root).entry(root, int(rolling.group(1)), prepare=True)}
    if researcher:
        number = int(researcher.group(1))
        if number < 1:
            raise ValueError("研究者使用正整数编号")
        state = json.loads(invoke(root, "research/engine.py", ["status", "--slot", str(number)], capture=True).stdout)
        active = state.get("active")
        return {"role": f"研究者{number}", "slot": number, "active": active,
                "save_paths": profiles.save_paths(root),
                "read_now": ["research/README.md", "research/prompts/researcher.md"],
                "workspace": f"research/workspaces/researcher-{number}",
                "commands": ([f"python3 run.py research packet {active['task']} --session <当前实际会话ID> --markdown --resume"] if active else [
                    "python3 run.py research sync",
                    f"python3 run.py research take --role author --slot {number} --session <实际会话ID> --model <实际模型>"])}
    if name in {"研究协调者", "协调者", "coordinator"}:
        return {"role": "研究协调者", "save_paths": profiles.save_paths(root), "read_now": ["research/README.md", "research/prompts/coordinator.md"],
                "commands": ["python3 run.py research sync", "python3 run.py research board"]}
    raise ValueError("Use 滚雪球1, 研究者1, or 研究协调者")


def verify(root):
    source = read(root / "SOURCE.json")
    current_path = root / "METHODS.json"
    current = read(current_path) if current_path.is_file() else source
    config = read(root / "workspace.json")
    profile = profiles.load(root)
    checked_lanes = [lane for lane in config["lanes"] if (root / lane["db"]).is_file()] if profile else config["lanes"]
    changed = []
    for directory in ["rolling", *(lane["root"] for lane in checked_lanes)]:
        for relative, expected in current["method_files"].items():
            path = root / directory / relative
            if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
                changed.append(f"{directory}/{relative}")
    for relative,expected in current.get("research_method_files",{}).items():
        path=root/relative
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest()!=expected:
            changed.append(relative)
    runtime_differences = []
    runtime_files = ["AGENTS.md", "START_HERE.md", "RUN_A.md", "research/A_rolling/DATA_TOOLS.md",
                     "research/A_rolling/knowledge.py", "research/A_rolling/packet.py", "research/A_rolling/refresh_context.py"]
    for lane in checked_lanes:
        for relative in runtime_files:
            path = root / lane["root"] / relative
            if not path.is_file() or path.read_bytes() != (root / "rolling" / relative).read_bytes():
                runtime_differences.append(f"{lane['root']}/{relative}")
    checked = []
    for item in [{"id": "base", "db": config["base_db"]}, *checked_lanes]:
        path = root / item["db"]
        with closing(sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)) as connection:
            checked.append({"id": item["id"],
                            "last_round": connection.execute("SELECT max(seq) FROM rounds").fetchone()[0],
                            "integrity": connection.execute("PRAGMA quick_check").fetchone()[0],
                            "foreign_key_errors": len(connection.execute("PRAGMA foreign_key_check").fetchall())})
    research_check = None
    research_path = profiles.state_path(root)
    if research_path.is_file():
        research_check = verify_research(root)
    elif "researchers" in config or config.get("researcher_registration") == "open":
        research_check = {"ok": False, "errors": ["研究台状态库不存在"]}
    return {"ok": not changed and not runtime_differences and all(x["integrity"] == "ok" and not x["foreign_key_errors"] for x in checked) and (research_check is None or research_check["ok"]),
            "changed_research_methods": changed, "runtime_differences": runtime_differences, "databases": checked,
            "research": research_check, "project": profile, "rolling": lane_module(root).status(root)}



def verify_research(root):
    from research import engine
    from research.catalog import Catalog
    errors = []
    with engine.state(root) as db, Catalog(root) as cat:
        integrity = db.execute("PRAGMA quick_check").fetchone()[0]
        fk = len(db.execute("PRAGMA foreign_key_check").fetchall())
        if integrity != "ok" or fk:
            errors.append("研究台 SQLite 完整性或外键错误")
        try:
            progress = engine.status(cat, db)
        except (ValueError, KeyError) as exc:
            errors.append(str(exc)); progress = None
        for row in db.execute("SELECT * FROM task"):
            stages = engine.SEATS["author"] + engine.SEATS["reviewer"]
            if row["state"] not in (*stages, "author_pool", "reviewer_pool", "approved", "published", "closed"):
                errors.append(f"任务 {row['id']} 状态不合法")
            if bool(row["owner"]) != (row["state"] in stages):
                errors.append(f"任务 {row['id']} 的阶段与认领人不一致")
            if bool(row["slot"]) != (row["state"] in engine.SEATS["author"]):
                errors.append(f"任务 {row['id']} 的研究位不一致")
            if row["slot"] and row["slot"] < 1:
                errors.append(f"任务 {row['id']} 的研究位越界")
            if not engine.refs(db, row["id"]):
                errors.append(f"任务 {row['id']} 缺少材料")
            for ref in engine.refs(db,row["id"]):
                try: cat.material(ref)
                except (ValueError,KeyError) as exc: errors.append(f"任务 {row['id']}: {exc}")
        for row in db.execute("SELECT * FROM publication"):
            ref=f"research:{row['name']}@{row['version']}"
            try:
                content=cat.show(row["kind"],ref)
                if row["parent"]:cat.show(row["kind"],row["parent"])
                if row["kind"] == "claim":
                    cat.show("report",content["report"])
                    engine.check_citations(cat,db,content["summary"])
                else:
                    engine.check_citations(cat,db,content["body"])
                    cat.trace(ref)
            except (ValueError,KeyError,sqlite3.Error) as exc: errors.append(f"{ref}: {exc}")
        for origin, lane in cat.dbs.items():
            if lane.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='external_dependencies'").fetchone():
                for kind, ref in lane.execute("SELECT DISTINCT kind,ref FROM external_dependencies"):
                    try: cat.show(kind, ref)
                    except (ValueError, KeyError) as exc: errors.append(f"{origin}: {exc}")
        return dict(ok=not errors, errors=errors, integrity=integrity, foreign_key_errors=fk, status=progress)


def sync_methods(root):
    current = read(root / "METHODS.json")
    config = read(root / "workspace.json")
    files = list(current["method_files"]) + current["runtime_files"]
    for path, expected in current["method_files"].items():
        if hashlib.sha256((root/"rolling"/path).read_bytes()).hexdigest()!=expected:
            raise ValueError(f"正式方法哈希不一致：{path}")
    updated=[]
    for lane in config["lanes"]:
        profile = profiles.load(root)
        if profile and (profile["kind"] != "rolling" or lane["number"] != profile["number"]):
            continue
        directory=root/lane["root"]
        if not (directory/"TASK.json").is_file():
            raise ValueError(f"先 prepare 建立 {lane['id']}")
        for relative in files:
            src=root/"rolling"/relative; dst=directory/relative
            if not dst.is_file() or src.read_bytes()!=dst.read_bytes():
                dst.parent.mkdir(parents=True,exist_ok=True)
                shutil.copy2(src,dst);updated.append(str(dst.relative_to(root)))
    return {"updated":updated,"note":"仅同步正式方法和运行代码，历史记录与数据库不变"}


def hash_file(path):
    digest=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""):digest.update(chunk)
    return digest.hexdigest()


def workspace_backup(root, out):
    """Run at a saved handoff, with agents not writing files. Hold DB writer reservations."""
    out=Path(out).resolve()
    if out.exists() or out.is_relative_to(root):
        raise ValueError("备份须使用工作区之外的全新目录")
    out.parent.mkdir(parents=True,exist_ok=True)
    cfg=read(root/"workspace.json")
    paths=[cfg["base_db"],*[lane["db"] for lane in cfg["lanes"]],
           *[path.relative_to(root).as_posix() for _,path in profiles.snapshots(root)]]
    if profiles.load(root):
        paths=[rel for rel in paths if (root/rel).is_file()]
    def tracked():
        return {p.relative_to(root).as_posix():(p.stat().st_size,p.stat().st_mtime_ns)
                for p in root.rglob("*") if p.is_file() and "__pycache__" not in p.parts
                and ".git" not in p.parts and p.suffix not in (".pyc",".pyo")
                and p.relative_to(root).as_posix() not in paths
                and not any(p.relative_to(root).as_posix()==v+tail for v in paths for tail in ("-wal","-shm","-journal"))}
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp, ExitStack() as stack:
        snapshot=Path(tmp)/"workspace";snapshot.mkdir()
        for rel in paths:
            db=stack.enter_context(closing(sqlite3.connect((root/rel).resolve().as_uri()+"?mode=rw",uri=True,timeout=30)))
            db.execute("BEGIN IMMEDIATE")
        before=tracked()
        for rel in before:
            target=snapshot/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(root/rel,target)
        for rel in paths:
            target=snapshot/rel;target.parent.mkdir(parents=True,exist_ok=True)
            with closing(sqlite3.connect((root/rel).resolve().as_uri()+"?mode=ro",uri=True)) as src, closing(sqlite3.connect(target)) as dst:
                src.backup(dst)
                if dst.execute("PRAGMA quick_check").fetchone()[0]!="ok":raise ValueError(f"备份校验失败 {rel}")
        if tracked()!=before:raise ValueError("备份期间工作文件变化，请在各席保存且暂停写入后重试")
        hashes={rel:hash_file(snapshot/rel) for rel in sorted([*before,*paths])}
        (snapshot/"BACKUP_MANIFEST.json").write_text(json.dumps({"files":hashes,"database_paths":paths},ensure_ascii=False,indent=2),encoding="utf-8")
        snapshot.rename(out)
    return {"backup":str(out),"files":len(hashes),"databases":len(paths)}


def workspace_restore(source, out):
    source=Path(source).resolve();out=Path(out).resolve()
    if out.exists() or out.is_relative_to(source):raise ValueError("恢复须使用全新目录")
    manifest=read(source/"BACKUP_MANIFEST.json")
    for rel, digest in manifest["files"].items():
        path=(source/rel).resolve()
        if not path.is_relative_to(source) or not path.is_file() or hash_file(path)!=digest:
            raise ValueError(f"备份文件校验失败 {rel}")
    out.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        target=Path(tmp)/"workspace";target.mkdir()
        for rel in manifest["files"]:
            dst=target/rel;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(source/rel,dst)
        target.rename(out)
    return {"restored":str(out),"next":"在恢复目录执行 python3 run.py verify；再按实际角色 enter"}

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    sub = parser.add_subparsers(dest="command", required=True)
    setup = sub.add_parser("prepare")
    setup.add_argument("--size", type=int, default=200)
    setup.add_argument("--researchers", type=int, help=argparse.SUPPRESS)
    setup.add_argument("--role", help="独立Chat身份：滚雪球N、研究者N、研究协调者")
    role = sub.add_parser("enter")
    role.add_argument("role")
    sub.add_parser("status")
    sub.add_parser("verify")
    sub.add_parser("sync-methods")
    sub.add_parser("paths")
    backup=sub.add_parser("backup");backup.add_argument("--out",type=Path,required=True)
    restore=sub.add_parser("restore");restore.add_argument("--from",dest="source",type=Path,required=True);restore.add_argument("--out",type=Path,required=True)
    for name in ("research", "catalog"):
        child = sub.add_parser(name, add_help=False)
        child.add_argument("args", nargs=argparse.REMAINDER)
    rolling = sub.add_parser("rolling", add_help=False)
    rolling.add_argument("number", type=int)
    rolling.add_argument("args", nargs=argparse.REMAINDER)
    args = parser.parse_args(argv)
    root = args.root.resolve()
    if args.command == "prepare":
        profile = profiles.activate(root, args.role) if args.role else profiles.load(root)
        only = [profile["number"]] if profile and profile["kind"] == "rolling" else ([] if profile else None)
        config = configure(root, args.size, args.researchers, only=only)
        for lane in config["lanes"]:
            if only is not None and lane["number"] not in only:
                continue
            lane_module(root).entry(root, lane["number"], prepare=True)
        result = invoke(root, "research/engine.py", ["sync"], capture=True) if not profile or profile["kind"] != "rolling" else None
        output({"lanes": len(config["lanes"]), "base_seq": config["base_seq"],
                "research": json.loads(result.stdout) if result else None, "project": profile,
                "save_paths": profiles.save_paths(root), "read_now": "README.md"})
    elif args.command == "paths":
        output({"project": profiles.load(root), "save_paths": profiles.save_paths(root)})
    elif args.command == "sync-methods":
        output(sync_methods(root))
    elif args.command == "backup":
        output(workspace_backup(root,args.out))
    elif args.command == "restore":
        output(workspace_restore(args.source,args.out))
    elif args.command == "enter":
        output(enter(root, args.role))
    elif args.command in {"research", "catalog"}:
        script = "research/engine.py" if args.command == "research" else "research/catalog.py"
        return invoke(root, script, args.args).returncode
    elif args.command == "rolling":
        profile = profiles.load(root)
        if profile and (profile["kind"] != "rolling" or profile["number"] != args.number):
            raise ValueError("本检出只写本人滚雪球队")
        lane_module(root).status(root, args.number)
        lane = root / f"lanes/rolling-{args.number}"
        command = [sys.executable, str(lane / "research/A_rolling/knowledge.py"),
                   "--db", str(lane / "research/A_rolling/state/knowledge.sqlite"), *args.args]
        return subprocess.call(command, cwd=lane)
    elif args.command == "status":
        research = invoke(root, "research/engine.py", ["status"], capture=True)
        output({"rolling": lane_module(root).status(root), "research": json.loads(research.stdout), "project": profiles.load(root)})
    else:
        result = verify(root)
        output(result)
        return 0 if result["ok"] else 1
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        raise SystemExit(str(exc))
